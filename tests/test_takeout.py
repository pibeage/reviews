import json
from datetime import date
from pathlib import Path
import tempfile
import unittest

from reviews.check_takeout import audit


class Archive(unittest.TestCase):
    def test_shards(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            day = date(2026, 12, 2)
            row = dict(name="accounts/a/locations/b/reviews/c", starRating="FOUR",
                       createTime="2026-12-01T03:00:00Z")
            (folder/"reviews.json").write_text(json.dumps(dict(reviews=[row])))
            self.assertFalse(audit(folder, 2, day)["count_matches"])
            shard = folder/"reviews-001.json"
            shard.write_text(json.dumps([dict(row, name=row["name"]+"2", reviewReply={"comment":"OK"})]))
            result = audit(folder, 2, day)
            self.assertEqual((result["previous_month"], result["replies"]), (2,1))
            self.assertTrue(result["count_matches"])
            for name in (row["name"], "accounts/a/locations/z/reviews/d", ""):
                shard.write_text(json.dumps([dict(row, name=name)]))
                with self.assertRaises(ValueError):
                    audit(folder, 2, day)
