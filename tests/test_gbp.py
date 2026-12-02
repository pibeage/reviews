from datetime import date
import unittest
from unittest.mock import Mock, patch
from zoneinfo import ZoneInfo

from reviews.gbp import GoogleRead, inspect_location, locate, login, pages, window

PARENT = "accounts/1/locations/2"


def item(rid, created):
    return dict(name=PARENT + "/reviews/" + rid, reviewId=rid,
                createTime=created, updateTime="2026-12-02T00:00:00.123456789Z",
                starRating="FOUR", reviewer={"displayName": "Not retained"})


def inspect(get):
    return inspect_location(get, PARENT, "Synthetic", date(2026, 12, 2), ZoneInfo("America/Toronto"))


class Pilot(unittest.TestCase):
    def test_boundaries_and_paging(self):
        dates = ["2025-12-01T04:59:59Z", "2025-12-01T05:00:00Z",
                 "2026-11-01T03:59:59Z", "2026-11-01T04:00:00Z",
                 "2026-12-01T04:59:59Z", "2026-12-01T05:00:00Z"]
        records = [item(str(i), d) for i, d in enumerate(dates)]
        records[1].update(comment="Synthetic", reviewReply={"comment": "Thanks"})
        get = Mock(side_effect=[dict(totalReviewCount=6, reviews=records[:1], nextPageToken="next"),
                                dict(totalReviewCount=6, reviews=records[1:])])
        _, rows, coverage = inspect(get)
        self.assertEqual((coverage["in_window"], coverage["previous_month"]), (4, 2))
        self.assertEqual(coverage["latest"], "2026-11-30")
        self.assertEqual(rows[0].response, "Thanks")
        self.assertNotIn("Not retained", str(rows))
        self.assertNotIn("reviewer", get.call_args.args[1]["fields"])
        self.assertEqual(get.call_args.args[1]["pageToken"], "next")
        self.assertEqual(window(date(2027, 1, 10))[1], date(2026, 12, 1))

    def test_incomplete(self):
        row = item("a", "2026-11-10T00:00:00Z")
        for records in ([row], [row, row], [dict(row, name="wrong")],
                        [dict(row, createTime="2026-01-01")]):
            with self.assertRaises(ValueError):
                inspect(Mock(return_value=dict(totalReviewCount=2, reviews=records)))
        with self.assertRaises(ValueError):
            inspect(Mock(side_effect=[dict(totalReviewCount=1, nextPageToken="a"),
                                      dict(totalReviewCount=0)]))
        with self.assertRaises(ValueError):
            list(pages(Mock(return_value=dict(nextPageToken="a")), "test"))
        self.assertEqual(inspect(Mock(return_value=dict(totalReviewCount=0)))[1], [])

    def test_store_check(self):
        location = dict(title="BlackToe Running", name="locations/2", storefrontAddress=dict(
            regionCode="CA", administrativeArea="ON", locality="Toronto",
            addressLines=["2488 Yonge St."]))
        get = Mock(return_value={"locations": [location]})
        self.assertEqual(locate(get, "midtown", "1")[0], PARENT)
        with self.assertRaises(ValueError):
            locate(get, "king-west", "1")
        with self.assertRaises(ValueError):
            locate(Mock(return_value={"locations": [location, location]}), "midtown", "1")

    def test_host_guard(self):
        with self.assertRaises(ValueError):
            GoogleRead("synthetic")("https://example.org", {})

    def test_oauth_configuration(self):
        try:
            from google_auth_oauthlib.flow import InstalledAppFlow
        except ImportError:
            self.skipTest("install gbp extra")
        with patch.object(InstalledAppFlow, "from_client_secrets_file") as factory:
            flow = factory.return_value
            flow.client_type = "installed"
            login("unused")
            self.assertTrue(factory.call_args.kwargs["autogenerate_code_verifier"])
            self.assertEqual(flow.run_local_server.call_args.kwargs["access_type"], "online")
