import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from reviews.engine import collect, snapshot, export
from reviews.sources import FileSource, FeedSource

FIXTURE = Path(__file__).resolve().parents[1] / "examples" / "synthetic.json"


class Collection(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.scope = (self.root / "db.sqlite", "synthetic", "demo", "b1")
        self.feed = json.loads(FIXTURE.read_text(encoding="utf-8"))
        self.a, self.b = self.feed["reviews"]

    def ingest(self):
        path = self.root / "feed.json"
        path.write_text(json.dumps(self.feed), encoding="utf-8")
        return collect(FileSource(path), *self.scope)

    def test_repeat_and_delta(self):
        self.feed["reviews"].append(self.a)
        self.assertEqual(self.ingest()["duplicates"], 1)
        before = snapshot(*self.scope)["reviews"]
        self.assertEqual(self.ingest()["unchanged"], 2)
        self.b.update(response="Updated", modified="2026-02-03")
        self.feed["reviews"] = [self.b, dict(review_id="c", rating=2)]
        stats = self.ingest()
        self.assertEqual((stats["inserted"], stats["updated"]), (1, 1))
        self.b.update(response=None, modified="2026-01-04")
        self.assertEqual(self.ingest()["stale"], 1)
        self.b.pop("modified")
        self.assertEqual(self.ingest()["stale"], 1)
        after = snapshot(*self.scope)["reviews"]
        self.assertEqual(after[0], before[0])
        self.assertEqual(after[1]["response"], "Updated")

    def test_rollback(self):
        self.ingest()
        before = snapshot(*self.scope)
        self.feed["business"]["name"] = "Changed"
        self.a["text"] = "Changed"
        self.feed["reviews"].append(dict(self.b, rating=1))
        with self.assertRaises(ValueError):
            self.ingest()
        self.assertEqual(snapshot(*self.scope), before)

    def test_identity(self):
        self.ingest()
        self.feed["business"]["business_id"] = "b2"
        with self.assertRaises(ValueError):
            self.ingest()
        self.scope = (*self.scope[:3], "b2")
        self.assertEqual(self.ingest()["inserted"], 2)
        with self.assertRaises(ValueError):
            snapshot(self.scope[0], "first-party", "demo", "b2")

    def test_invalid_records(self):
        for patch in [dict(reviewer="unexpected"), dict(rating=True), dict(rating=6),
                      dict(published="2026-02-30"), dict(published="2026-01-02T00:00:00"),
                      dict(review_id=" "), dict(modified="2025-01-01")]:
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                self.feed["reviews"] = [dict(self.a, **patch)]
                self.ingest()
        self.assertFalse(self.scope[0].exists())

    def test_dates(self):
        self.a["published"] = "2026-01-02T23:30:00-05:00"
        self.b.pop("published")
        self.ingest()
        rows = snapshot(*self.scope, "2026-01-03", "2026-01-03")["reviews"]
        self.assertEqual([r["review_id"] for r in rows], ["a"])
        with self.assertRaises(ValueError):
            snapshot(*self.scope, "2026-01-03", "2026-01-01")

    def test_exports(self):
        self.a["text"] = ' =1+1, "café"\nnext'
        self.ingest()
        data = snapshot(*self.scope)
        path = self.root / "out.csv"
        export(data, path)
        with path.open(encoding="utf-8-sig", newline="") as stream:
            row = next(csv.DictReader(stream))
        self.assertEqual(row["text"], "'" + self.a["text"])
        self.assertEqual(row["origin"], "synthetic")
        with self.assertRaises(FileExistsError):
            export(data, path)
        path = path.with_suffix(".json")
        export(data, path)
        self.assertEqual(json.loads(path.read_text(encoding="utf-8")), data)

    def test_cli_requires_mode(self):
        cmd = [sys.executable, "-m", "reviews.cli", "collect", "demo", "b1",
               "--file", str(FIXTURE), "--db", str(self.scope[0])]
        for mode in ([], ["--authorized"]):
            self.assertNotEqual(subprocess.run(cmd + mode, capture_output=True).returncode, 0)
        self.assertFalse(self.scope[0].exists())
        subprocess.run(cmd + ["--synthetic"], capture_output=True, check=True)

    def test_urls(self):
        for url in ("http://example.org", "https://user@example.org", "https://example.org?q=1"):
            with self.assertRaises(ValueError):
                FeedSource(url)
