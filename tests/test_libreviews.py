import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from reviews.engine import collect
from reviews.libreviews import LibReviews, LICENSE, parse, save

RID = "00000000-0000-4000-8000-000000000001"
HEADER = """
<link type="application/atom+xml" href="/demo/atom/en">
<script type="application/ld+json">
{"name":"Synthetic","aggregateRating":{"reviewCount":"1","ratingValue":"3"}}
</script>
"""
ROW = f"""
<div class="feed-review" id="review-{RID}">
<a href="/review/{RID}">link</a>
<div class="review-byline"><a href="/user/example">Example</a>
<span id="preview-review-byline-date">3/4/2024, 12:15 PM</span></div>
<div class="review-rating"><img alt="3 stars"></div>
<div class="review-title">Lunch</div>
<div class="review-excerpt-text">Soup &amp; bread<script>hidden</script></div>
</div>
"""


class OpenSource(unittest.TestCase):
    def test_export(self):
        batch = parse(HEADER + ROW + ROW, "demo")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.json"
            save(batch, path)
            row, = json.loads(path.read_text(encoding="utf8"))["reviews"]
            self.assertEqual(row["attribution"], "Example")
            self.assertEqual(row["license"], LICENSE)
            self.assertEqual(row["published"], "2024-03-04")
            self.assertEqual(row["text"], "Lunch\nSoup & bread")
            self.assertTrue(row["permalink"].endswith(RID))
            with self.assertRaises(ValueError):
                save(batch, path.with_suffix(".csv"))
            with patch.object(LibReviews, "fetch", return_value=batch):
                with self.assertRaises(ValueError):
                    collect(LibReviews("demo"), path, batch.origin, batch.source, "demo")

    def test_fail_closed(self):
        for page in (HEADER, HEADER.replace('"1"', '"2"') + ROW,
                     HEADER + ROW.replace("/user/", "/other/"),
                     HEADER + ROW + ROW.replace("Lunch", "Dinner"),
                     HEADER.replace("/demo/", "/other/") + ROW):
            with self.assertRaises(ValueError):
                parse(page, "demo")

    def test_restrictions(self):
        for name in ("api", "../api", "https://example.org/demo", "demo?q=1", "demo%2Fapi"):
            with self.assertRaises(ValueError):
                LibReviews(name)
        with patch("reviews.libreviews.get", return_value="User-agent: *\nDisallow: /") as get:
            with self.assertRaises(ValueError):
                LibReviews("https://lib.reviews/demo").fetch()
            get.assert_called_once_with("robots.txt", "text/plain")
