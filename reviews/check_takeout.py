"""Local diagnostic for the reported Takeout format. No import or export."""
import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import sys
from zoneinfo import ZoneInfo

from .gbp import STARS, stamp, window
from .sources import unique_keys


def audit(folder, expected, today):
    if expected < 1:
        raise ValueError("positive live count required")
    start, previous, end = window(today)
    zone = ZoneInfo("America/Toronto")
    seen, parents, months = set(), set(), set()
    result = dict(files=0, reviews=0, comments=0, replies=0, updated=0,
                  in_window=0, previous_month=0, start=str(start), end_exclusive=str(end))
    budget = 32_000_000
    for path in sorted(folder.glob("reviews*.json")):
        if path.is_symlink() or not path.is_file() or result["files"] >= 200:
            raise ValueError("unsafe input")
        with path.open("rb") as stream:
            raw = stream.read(budget+1)
        budget -= len(raw)
        if budget < 0:
            raise ValueError("oversized archive")
        data = json.loads(raw, object_pairs_hook=unique_keys)
        records = data["reviews"] if isinstance(data, dict) else data
        if not isinstance(records, list):
            raise ValueError("unsupported schema")
        result["files"] += 1
        for row in records:
            match = re.fullmatch(r"(accounts/[^/]+/locations/[^/]+)/reviews/([^/]+)", row["name"])
            if not match or match[2] in seen or row["starRating"] not in STARS:
                raise ValueError("missing identity, duplicate or invalid rating")
            parents.add(match[1])
            seen.add(match[2])
            created = stamp(row["createTime"])
            day = created.astimezone(zone).date()
            if row.get("updateTime"):
                if stamp(row["updateTime"]) < created:
                    raise ValueError("invalid edit date")
                result["updated"] += 1
            if start <= day < end:
                result["in_window"] += 1
                result["previous_month"] += int(day >= previous)
                months.add((day.year, day.month))
            result["comments"] += bool((row.get("comment") or "").strip())
            reply = row.get("reviewReply") or {}
            result["replies"] += bool((reply.get("comment") or "").strip())
            if reply.get("updateTime"):
                stamp(reply["updateTime"])
    if len(parents) != 1:
        raise ValueError("missing or mixed location")
    result.update(reviews=len(seen), expected=expected, count_matches=len(seen)==expected,
                  observed_months=len(months))
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--expected", type=int, required=True)
    p.add_argument("--authorized", action="store_true", required=True)
    args = p.parse_args()
    if not sys.stdout.isatty():
        p.error("private interactive terminal required")
    try:
        result = audit(args.folder, args.expected, datetime.now(ZoneInfo("America/Toronto")).date())
    except Exception:
        p.exit(1, "Unsupported or inconsistent archive. Coverage unknown.\n")
    print(json.dumps(result, indent=2))
    if not result["count_matches"]:
        p.exit(1, "Count mismatch. Do not treat as complete.\n")


if __name__ == "__main__":
    main()
