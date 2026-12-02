"""Single-page, low-volume collector for openly licensed item reviews."""
import argparse
from datetime import datetime, timezone
from http.client import HTTPException
import json
from pathlib import Path
import re
import time
from typing import Literal
from urllib.error import HTTPError
from urllib.request import Request, build_opener
from uuid import UUID

from lxml import html, etree

from .engine import export
from .model import Batch, Business, Label, Review
from .sources import NoRedirect

ROOT = "https://lib.reviews/"
LICENSE = "https://creativecommons.org/licenses/by-sa/4.0/"


class LicensedReview(Review):
    attribution: Label
    permalink: str
    license: str = LICENSE
    changes: str = "Plain-text listing excerpt. Formatting and media omitted. Share under CC BY-SA 4.0."


class OpenBatch(Batch):
    origin: Literal["open-license"] = "open-license"
    source: Literal["lib.reviews"] = "lib.reviews"
    reviews: list[LicensedReview]


def get(path, mime):
    request = Request(ROOT + path, headers={
        "User-Agent": "ReviewIntelligence/0.2", "Accept-Language": "en", "Accept": mime
    })
    with build_opener(NoRedirect()).open(request, timeout=20) as response:
        if response.status != 200 or response.headers.get_content_type() != mime:
            raise ValueError("unexpected response")
        raw = response.read(2_000_001)
        if len(raw) > 2_000_000:
            raise ValueError("oversized response")
        return raw.decode("utf-8")


def one(nodes):
    if len(nodes) != 1:
        raise ValueError("unexpected layout")
    return nodes[0]


def parse(page, slug):
    doc = html.fromstring(page, parser=html.HTMLParser(no_network=True))
    if "/" + slug + "/atom/en" not in doc.xpath("//link[@type='application/atom+xml']/@href"):
        raise ValueError("item mismatch")
    item = json.loads(one(doc.xpath("//script[@type='application/ld+json']/text()")))
    aggregate = item["aggregateRating"]
    business = Business(business_id=slug, name=item["name"],
                        overall_rating=float(aggregate["ratingValue"]),
                        total_reviews=int(aggregate["reviewCount"]))
    rows = {}
    for node in doc.find_class("feed-review"):
        rid = str(UUID(node.attrib["id"].removeprefix("review-")))
        if "/review/" + rid not in node.xpath(".//a/@href"):
            raise ValueError("missing permalink")
        byline = one(node.find_class("review-byline"))
        author = one(byline.xpath(".//a[starts-with(@href,'/user/')]")).text_content()
        displayed = one(byline.xpath(".//span[@id='preview-review-byline-date']/text()"))
        day = datetime.strptime(displayed.split(",")[0], "%m/%d/%Y").date().isoformat()
        stars = one(node.find_class("review-rating")).xpath(".//img/@alt")
        rating = one([int(s[0]) for s in stars if re.fullmatch(r"[1-5] stars?", s)])
        body = one(node.find_class("review-excerpt-text"))
        for element in body.xpath(".//script|.//style|.//iframe"):
            element.drop_tree()
        title = one(node.find_class("review-title")).text_content().strip()
        content = " ".join(" ".join(body.itertext()).split())
        if not content:
            raise ValueError("empty excerpt")
        review = LicensedReview(review_id=rid, published=day, rating=rating,
                                text=title + "\n" + content, attribution=author,
                                permalink=ROOT + "review/" + rid)
        if rid in rows and review != rows[rid]:
            raise ValueError("conflicting duplicate")
        rows[rid] = review
    if not rows or len(rows) != business.total_reviews:
        raise ValueError("incomplete listing")
    return OpenBatch(business=business, reviews=list(rows.values()))


class LibReviews:
    def __init__(self, identifier):
        self.slug = identifier.removeprefix(ROOT)
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,149}", self.slug) or self.slug == "api":
            raise ValueError("expected a canonical item slug")

    def fetch(self) -> OpenBatch:
        rules = get("robots.txt", "text/plain").strip().splitlines()
        # Fail closed on any policy change, including unknown directives.
        if rules != ["User-agent: *", "Disallow: /api/"]:
            raise ValueError("robots policy requires review")
        time.sleep(3)
        return parse(get(self.slug, "text/html"), self.slug)


def save(batch, path):
    if Path(path).suffix.lower() != ".json":
        raise ValueError("JSON required to preserve attribution")
    now = datetime.now(timezone.utc).isoformat()
    data = batch.model_dump()
    data.update(business_collected_at=now, listing=ROOT + batch.business.business_id,
                coverage="One item page, displayed excerpts only")
    for row in data["reviews"]:
        row["collected_at"] = now
    export(data, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("item")
    parser.add_argument("output", type=Path)
    parser.add_argument("--accept-by-sa", action="store_true", required=True)
    args = parser.parse_args()
    if args.output.suffix.lower() != ".json" or args.output.exists():
        parser.error("provide a new .json output path")
    try:
        batch = LibReviews(args.item).fetch()
        save(batch, args.output)
    except HTTPError as exc:
        exc.close()
        parser.exit(1, f"HTTP {exc.code}. Stop and check source restrictions before retrying.\n")
    except (OSError, HTTPException, ValueError, KeyError, TypeError, etree.LxmlError,
            OverflowError, RecursionError) as exc:
        parser.exit(1, f"Collection stopped ({type(exc).__name__}). See DATA_ACQUISITION.md.\n")
    print(f"lib.reviews: {len(batch.reviews)} of {batch.business.total_reviews} listed reviews")


if __name__ == "__main__":
    main()
