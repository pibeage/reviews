"""Interactive, in-memory Google Business Profile coverage pilot."""
import argparse
from datetime import date, datetime, timezone
import json
import re
import time
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, build_opener
from zoneinfo import ZoneInfo

from .model import Business, Review
from .sources import NoRedirect

SCOPE = "https://www.googleapis.com/auth/business.manage"
ACCOUNTS = "https://mybusinessaccountmanagement.googleapis.com/v1/accounts"
INFO = "https://mybusinessbusinessinformation.googleapis.com/v1/"
REVIEWS = "https://mybusiness.googleapis.com/v4/"
STARS = dict(ONE=1, TWO=2, THREE=3, FOUR=4, FIVE=5)
STORES = {"midtown": "2488 yonge", "king-west": "95 bathurst"}


def login(filename):
    from google_auth_oauthlib.flow import InstalledAppFlow

    flow = InstalledAppFlow.from_client_secrets_file(
        filename, scopes=[SCOPE], autogenerate_code_verifier=True
    )
    if flow.client_type != "installed":
        raise ValueError("Desktop OAuth client required")
    return flow.run_local_server(
        host="127.0.0.1", port=0, timeout_seconds=180, access_type="online",
        prompt="select_account", authorization_prompt_message="Sign in using your browser."
    ).token


class GoogleRead:
    def __init__(self, token):
        self.token = token
        self.opener = build_opener(NoRedirect())
        self.remaining = 100

    def __call__(self, endpoint, params):
        if endpoint != ACCOUNTS and not (
            re.fullmatch(re.escape(INFO) + r"accounts/[0-9]+/locations", endpoint)
            or re.fullmatch(re.escape(REVIEWS) + r"accounts/[0-9]+/locations/[0-9]+/reviews", endpoint)
        ):
            raise ValueError("unexpected endpoint")
        if self.remaining <= 0:
            raise ValueError("request budget exhausted")
        self.remaining -= 1
        time.sleep(1)
        request = Request(endpoint + "?" + urlencode(params),
                          headers={"Authorization": "Bearer " + self.token})
        with self.opener.open(request, timeout=20) as response:
            raw = response.read(4_000_001)
            if response.status != 200 or len(raw) > 4_000_000:
                raise ValueError("unexpected response")
            return json.loads(raw)


def pages(get, endpoint, **params):
    seen = set()
    for _ in range(100):
        page = get(endpoint, params.copy())
        yield page
        token = page.get("nextPageToken")
        if not token:
            return
        if token in seen:
            raise ValueError("pagination loop")
        seen.add(token)
        params["pageToken"] = token
    raise ValueError("page limit")


def locate(get, store, account_id):
    account = "accounts/" + account_id
    if not re.fullmatch(r"accounts/[0-9]+", account):
        raise ValueError("invalid account")
    matches = []
    for page in pages(get, INFO + account + "/locations",
                      readMask="name,title,storefrontAddress", pageSize=100):
        for loc in page.get("locations", []):
            addr = loc.get("storefrontAddress", {})
            lines = addr.get("addressLines", [])
            if (addr.get("regionCode") == "CA" and addr.get("locality", "").lower() == "toronto"
                    and addr.get("administrativeArea", "").lower() in ("on", "ontario")
                    and re.match(r"^blacktoe running\b", loc["title"], re.I)
                    and lines and re.fullmatch(STORES[store] + r" (street|st\.?)",
                                               lines[0].strip(), re.I)):
                matches.append(loc)
    if len(matches) != 1 or not re.fullmatch(r"locations/[0-9]+", matches[0]["name"]):
        raise ValueError("missing or ambiguous address")
    return account + "/" + matches[0]["name"], matches[0]["title"]


def stamp(value):
    # Google timestamps can have nine fractional digits. Model precision is microseconds.
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d{1,9})?Z", value):
        raise ValueError("expected Google UTC timestamp")
    return datetime.fromisoformat(value)


def window(today):
    end = today.replace(day=1)
    previous = date(end.year - (end.month == 1), (end.month - 2) % 12 + 1, 1)
    return end.replace(year=end.year - 1), previous, end


def inspect_location(get, parent, title, today, zone):
    """Return structured rows and coverage only in this session. Never use engine.collect."""
    if not re.fullmatch(r"accounts/[0-9]+/locations/[0-9]+", parent):
        raise ValueError("invalid location")
    start, previous, end = window(today)
    seen, rows, days = set(), [], []
    business = None
    count_pages = 0
    for page in pages(get, REVIEWS + parent + "/reviews", pageSize=50, orderBy="updateTime desc",
                      fields="totalReviewCount,averageRating,nextPageToken,"
                             "reviews(name,reviewId,starRating,comment,createTime,updateTime,reviewReply(comment))"):
        count_pages += 1
        current = Business(business_id=parent, name=title, total_reviews=page["totalReviewCount"],
                           overall_rating=page.get("averageRating") or None)
        if current.total_reviews is None or (business is not None and current != business):
            raise ValueError("missing or changing totals")
        business = current
        for item in page.get("reviews", []):
            rid = item["reviewId"]
            if not rid or rid != rid.strip() or rid in seen or item["name"] != parent + "/reviews/" + rid:
                raise ValueError("duplicate or unexpected review")
            seen.add(rid)
            created = stamp(item["createTime"])
            day = created.astimezone(zone).date()
            if start <= day < end:
                rows.append(Review(review_id=rid, rating=STARS[item["starRating"]],
                                   text=item.get("comment"), published=created.isoformat(),
                                   modified=stamp(item["updateTime"]).isoformat(),
                                   response=item.get("reviewReply", {}).get("comment")))
                days.append(day)
    if len(seen) != business.total_reviews:
        raise ValueError("incomplete review count")
    return business, rows, dict(
        source="google-business-profile", collected_at=datetime.now(timezone.utc).isoformat(),
        pages=count_pages, listed=business.total_reviews, unique=len(seen),
        overall_rating=business.overall_rating, start=str(start), end_exclusive=str(end),
        previous_month_start=str(previous), previous_month=sum(d >= previous for d in days),
        in_window=len(rows), earliest=str(min(days)) if days else None,
        latest=str(max(days)) if days else None,
        months_observed=len({(d.year, d.month) for d in days})
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("store", choices=STORES)
    parser.add_argument("--client", required=True, help="trusted Google Desktop OAuth JSON path")
    parser.add_argument("--authorized", action="store_true", required=True,
                        help="confirm location, discovery and transient coverage reporting are approved")
    args = parser.parse_args()
    import sys
    if not sys.stdout.isatty() or not sys.stdin.isatty():
        parser.error("interactive terminal required")
    try:
        zone = ZoneInfo("America/Toronto")
        get = GoogleRead(login(args.client))
        accounts = []
        for page in pages(get, ACCOUNTS, fields="accounts(name,accountName),nextPageToken"):
            accounts.extend(page.get("accounts", []))
        for i, account in enumerate(accounts, 1):
            print(i, json.dumps(account.get("accountName", account["name"])))
        index = int(input("Choose the authorized BlackToe account number: "))
        if not 1 <= index <= len(accounts):
            raise ValueError("invalid selection")
        parent, title = locate(get, args.store, accounts[index-1]["name"].removeprefix("accounts/"))
        if input(f"Read {args.store} ({STORES[args.store]} St, Toronto)? Type YES: ") != "YES":
            return
        business, rows, coverage = inspect_location(get, parent, title, datetime.now(zone).date(), zone)
        print(json.dumps(dict(store=args.store, **coverage), indent=2))
    except HTTPError as exc:
        exc.close()
        parser.exit(1, f"HTTP {exc.code}. Stopped without retry. Coverage unknown.\n")
    except Exception as exc:
        # OAuth and validation exceptions can contain credentials or raw content.
        parser.exit(1, f"Stopped ({type(exc).__name__}). Coverage unknown. See BLACKTOE_PILOT.md.\n")


if __name__ == "__main__":
    main()
