import argparse
from datetime import date
from http.client import HTTPException
import json
import sqlite3

from .engine import collect, export, snapshot
from .sources import FeedSource, FileSource


def day(value):
    if date.fromisoformat(value).isoformat() != value:
        raise ValueError("expected YYYY-MM-DD")
    return value


def main():
    parser = argparse.ArgumentParser(description="Collect authorized first-party reviews")
    commands = parser.add_subparsers(dest="command", required=True)
    ingest = commands.add_parser("collect")
    save = commands.add_parser("export")
    for command in (ingest, save):
        command.add_argument("source", help="stable feed namespace")
        command.add_argument("business_id")
        command.add_argument("--db", default="reviews.sqlite")
        mode = command.add_mutually_exclusive_group(required=True)
        mode.add_argument("--synthetic", action="store_true")
        mode.add_argument("--authorized", action="store_true",
                          help="confirm rights to access, store and export first-party data")
    inputs = ingest.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--file")
    inputs.add_argument("--url")
    save.add_argument("output", help="new .csv or .json path")
    save.add_argument("--start", type=day)
    save.add_argument("--end", type=day)
    args = parser.parse_args()
    origin = "synthetic" if args.synthetic else "first-party"
    scope = (args.db, origin, args.source, args.business_id)
    try:
        if args.command == "collect":
            adapter = FeedSource(args.url) if args.url is not None else FileSource(args.file)
            result = collect(adapter, *scope)
        else:
            data = snapshot(*scope, args.start, args.end)
            export(data, args.output)
            result = {"exported": len(data["reviews"])}
    except (OSError, ValueError, OverflowError, RecursionError, sqlite3.Error, HTTPException) as exc:
        # Validation errors and transport exceptions may contain raw customer data.
        parser.exit(1, f"{args.command} failed ({type(exc).__name__}). See README troubleshooting.\n")
    print(json.dumps(dict(origin=origin, **result)))


if __name__ == "__main__":
    main()
