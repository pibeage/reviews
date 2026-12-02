"""Source-neutral monthly summaries. Lexicons are supplied by the caller."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
import re
from zoneinfo import ZoneInfo

from .model import Review


@dataclass(frozen=True)
class Topic:
    name: str
    praise: tuple[str, ...]
    complaint: tuple[str, ...]
    action: str


def month(day):
    return day.year * 12 + day.month - 1


def bucket():
    return dict(n=0, stars=[0]*5, mentions=Counter(), problems=Counter(), thanks=Counter())


def summarize(records, topics, roster, timezone):
    """records yields (site, Review). One deduplicated, authorized cohort per call."""
    zone = ZoneInfo(timezone)
    groups = defaultdict(bucket)
    seen = set()
    for site, row in records:
        if not isinstance(row, Review) or not row.published:
            raise ValueError("dated normalized review required")
        key = (site, row.review_id)
        if key in seen or not site:
            raise ValueError("duplicate review or missing site")
        seen.add(key)
        day = datetime.fromisoformat(row.published)
        period = month(day.astimezone(zone) if day.tzinfo else day)
        if row.rating is not None and row.rating != int(row.rating):
            raise ValueError("distribution requires integer stars")
        body = (row.text or "").casefold()
        problems, mentions = set(), set()
        for i, topic in enumerate(topics):
            if any(p.casefold() in body for p in topic.complaint):
                problems.add(i)
            if i in problems or any(p.casefold() in body for p in topic.praise):
                mentions.add(i)
        for scope in (site, None):
            group = groups[scope, period]
            group["n"] += 1
            if row.rating is not None:
                group["stars"][int(row.rating)-1] += 1
            group["problems"].update(problems)
            group["mentions"].update(mentions)
            if (row.rating or 0) >= 4 and not problems:
                for name in roster.get(site, ()):
                    if re.search(r"(?:^|[.!] )thanks to " + re.escape(name.casefold()) + r"[.!]", body):
                        group["thanks"][site, name] += 1
    return groups


def average(stars):
    return sum(i*n for i, n in enumerate(stars, 1))/sum(stars) if sum(stars) else None


def panel(groups, site, period, topics):
    current, prior, earlier = [groups.get((site, period-i), bucket()) for i in range(3)]
    signals = []
    for i, topic in enumerate(topics):
        a, b, c = [g["problems"][i] for g in (current, prior, earlier)]
        rising = (min(current["n"], prior["n"]) >= 10 and a >= 3
                  and 100*(a*prior["n"]-b*current["n"]) >= 5*current["n"]*prior["n"])
        recurring = min(a, b, c) >= 2
        status = "Emerging" if rising else "Recurring" if recurring else "Monitor"
        signals.append(dict(topic=topic.name, mentions=current["mentions"][i], count=a,
                            prior=b, status=status, action=topic.action))
    signals.sort(key=lambda s: (s["status"] == "Monitor", -s["count"], s["topic"]))
    thanks = [dict(site=s, name=name, count=n)
              for (s, name), n in sorted(current["thanks"].items()) if n >= 3]
    return dict(n=current["n"], stars=current["stars"], avg=average(current["stars"]),
                signals=signals, thanks=thanks)
