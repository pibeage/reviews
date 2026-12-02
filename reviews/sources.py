"""Input adapters for trusted, operator-selected first-party feeds."""
import json
from pathlib import Path
from typing import Protocol
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from .model import Batch

LIMIT = 10 * 1024 * 1024


class Source(Protocol):
    def fetch(self) -> Batch: ...


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate JSON property")
        obj[key] = value
    return obj


def decode(stream):
    raw = stream.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise ValueError("feed exceeds 10 MiB")
    return Batch.model_validate(json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_keys))


class FileSource:
    def __init__(self, path):
        self.path = Path(path)

    def fetch(self):
        with self.path.open("rb") as stream:
            return decode(stream)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


class FeedSource:
    def __init__(self, url):
        parts = urlsplit(url)
        if (parts.scheme != "https" or not parts.hostname or parts.username is not None
                or parts.query or parts.fragment):
            raise ValueError("expected a plain HTTPS feed URL")
        self.url = url

    def fetch(self):
        request = Request(self.url, headers={
            "Accept": "application/json", "User-Agent": "ReviewIntelligence/0.1"
        })
        with build_opener(NoRedirect()).open(request, timeout=20) as stream:
            if stream.status != 200 or stream.headers.get_content_type() != "application/json":
                raise ValueError("expected HTTP 200 JSON")
            return decode(stream)
