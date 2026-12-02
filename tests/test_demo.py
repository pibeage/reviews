import json
import unittest
from datetime import date
from reviews.analytics import Topic, month, panel, summarize
from reviews.demo import generate, report
from reviews.model import Review


class Analytics(unittest.TestCase):
    def test_report(self):
        records = list(generate())
        self.assertEqual(records, list(generate()))
        self.assertEqual(len(records), 1500)
        page = report(records)
        d = json.loads(page.split('id="data">')[1].split('</script>')[0])
        self.assertEqual(len(d["panels"]), 5)
        for i, scope in enumerate(d["panels"]):
            for j, p in enumerate(scope):
                ratings = [r.rating for s, r in records if r.published.startswith(d["months"][j])
                           and (not i or s == d["sites"][i])]
                self.assertEqual(p["n"], len(ratings))
                self.assertEqual(p["stars"], [ratings.count(k) for k in range(1, 6)])
                self.assertAlmostEqual(p["avg"], sum(ratings)/len(ratings))
        a, b = d["panels"][0][-1]["signals"][:2]
        self.assertEqual((a["status"], b["status"]), ("Emerging", "Recurring"))
        self.assertNotIn("synthetic-24", page)

    def test_local_calendar_and_duplicates(self):
        r = Review(review_id="a", rating=4, published="2026-12-01T04:59:59Z")
        def run(rows):
            return summarize(rows, [], {}, "America/Toronto")
        g = run([("a", r), ("b", r)])
        self.assertEqual(g[None, month(date(2026, 11, 1))]["n"], 2)
        with self.assertRaises(ValueError):
            run([("a", r)]*2)

    def test_recognition_and_missing_rating(self):
        topics = [Topic("Noise", ("quiet",), ("noisy",), "Inspect rooms")]
        def result(extra):
            samples = [(5,"Thanks to Jo!")] * (2+extra) + [
                (5,"Noisy. Thanks to Jo!"), (1,"Thanks to Jo!"),
                (5,"Thanks to John!"), (None,"Quiet.")]
            records = [("A", Review(review_id=str(i), rating=r, text=t, published="2026-01-01"))
                       for i, (r,t) in enumerate(samples)]
            g = summarize(records, topics, {"A":["Jo"]}, "UTC")
            return panel(g, None, 2026*12, topics)
        self.assertFalse(result(0)["thanks"])
        p = result(1)
        self.assertEqual(p["thanks"][0]["count"], 3)
        self.assertEqual(p["n"]-sum(p["stars"]), 1)
        self.assertEqual(p["signals"][0]["count"], 1)
