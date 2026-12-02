import csv
import json
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
import unicodedata

from .model import Business, Review
from .sources import Source


def identity(origin, source, business_id):
    return json.dumps([origin, source, business_id])


def collect(adapter: Source, db, origin, source, business_id):
    batch = adapter.fetch()
    if batch.origin not in ("synthetic", "first-party"):
        raise ValueError("source requires a license-preserving export")
    key = identity(origin, source, business_id)
    if key != identity(batch.origin, batch.source, batch.business.business_id):
        raise ValueError("feed identity mismatch")
    stats = dict(inserted=0, updated=0, unchanged=0, stale=0, duplicates=0)
    seen = {}
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.execute("BEGIN IMMEDIATE")
        conn.execute("""CREATE TABLE IF NOT EXISTS businesses
                        (key TEXT PRIMARY KEY, payload TEXT, collected TEXT)""")
        conn.execute("""CREATE TABLE IF NOT EXISTS reviews
                        (key TEXT, id TEXT, payload TEXT, collected TEXT, PRIMARY KEY(key,id))""")
        now = datetime.now(timezone.utc).isoformat()
        conn.execute("INSERT OR REPLACE INTO businesses VALUES (?,?,?)",
                     (key, batch.business.model_dump_json(), now))
        for review in batch.reviews:
            rid = review.review_id
            payload = review.model_dump_json()
            if rid in seen:
                if seen[rid] != payload:
                    raise ValueError("conflicting duplicate")
                stats["duplicates"] += 1
                continue
            seen[rid] = payload
            old = conn.execute("SELECT payload FROM reviews WHERE key=? AND id=?",
                               (key, rid)).fetchone()
            if old:
                if old[0] == payload:
                    stats["unchanged"] += 1
                    continue
                previous = json.loads(old[0])["modified"]
                if previous and (not review.modified or review.modified < previous):
                    stats["stale"] += 1
                    continue
            conn.execute("INSERT OR REPLACE INTO reviews VALUES (?,?,?,?)",
                         (key, rid, payload, now))
            stats["updated" if old else "inserted"] += 1
    return stats


def snapshot(db, origin, source, business_id, start=None, end=None):
    if start and end and start > end:
        raise ValueError("inverted range")
    key = identity(origin, source, business_id)
    uri = Path(db).resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as conn:
        conn.execute("BEGIN")
        row = conn.execute("SELECT payload,collected FROM businesses WHERE key=?", (key,)).fetchone()
        if not row:
            raise ValueError("unknown business")
        result = dict(origin=origin, source=source, business=json.loads(row[0]),
                      business_collected_at=row[1], reviews=[])
        for payload, collected in conn.execute(
            "SELECT payload,collected FROM reviews WHERE key=? ORDER BY id", (key,)
        ):
            review = json.loads(payload)
            day = (review["published"] or "")[:10]
            if (start or end) and (not day or (start and day < start) or (end and day > end)):
                continue
            result["reviews"].append(dict(review, collected_at=collected))
        return result


def spreadsheet_safe(value):
    if isinstance(value, str):
        check = unicodedata.normalize("NFKC", value).lstrip()
        if check.startswith(("=", "+", "-", "@")) or value.startswith(("\t", "\r", "\n")):
            return "'" + value
    return value


def export(data, output):
    path = Path(output)
    suffix = path.suffix.lower()
    if suffix not in (".json", ".csv"):
        raise ValueError("unknown format")
    stream = path.open("x", encoding="utf-8-sig" if suffix == ".csv" else "utf-8", newline="")
    try:
        with stream:
            if suffix == ".json":
                json.dump(data, stream, ensure_ascii=False, indent=2)
            else:
                fields = ["origin", "source", *Business.model_fields, "business_collected_at",
                          *Review.model_fields, "collected_at"]
                writer = csv.DictWriter(stream, fields)
                writer.writeheader()
                for review in data["reviews"]:
                    row = dict(origin=data["origin"], source=data["source"],
                               business_collected_at=data["business_collected_at"],
                               **data["business"], **review)
                    writer.writerow({k: spreadsheet_safe(v) for k, v in row.items()})
    except BaseException:
        path.unlink()
        raise
