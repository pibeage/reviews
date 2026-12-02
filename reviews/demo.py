"""Deterministic fictional cohort. No real-data input or network access."""
import argparse
import calendar
import json
from importlib.resources import files
from pathlib import Path
import random

from .analytics import Topic, summarize, panel
from .model import Review

ROSTER = {"Canal": ("Ari", "Jo"), "Grove": ("Bo", "Remy"),
          "Ridge": ("Kit", "Luca"), "Quay": ("Noa", "Sid")}
TOPICS = (
    Topic("Wait times", ("served right away", "no queue"), ("long wait", "waited 30 minutes"),
          "Trial a separate pickup queue on weekends. Check wait complaints next month."),
    Topic("Size availability", ("had my size", "plenty of widths"), ("size sold out", "no wide sizes"),
          "Log missed sizes by model for two weeks. Transfer stock before the weekend."),
    Topic("Shoe fitting", ("checked my stride", "fit feels perfect"), ("rushed fitting", "heel slips"),
          "Add a heel check and a short test run to each fitting. Track fit-related returns."),
    Topic("Service", ("patient advice", "friendly staff"), ("felt ignored", "staff seemed dismissive"),
          "Assign a floor greeter at peak hours. Review service feedback weekly."),
    Topic("Delivery", ("arrived early", "easy online order"), ("late delivery", "tracking never updated"),
          "Audit delayed orders with the carrier and flag stalled shipments daily."),
    Topic("Run club", ("welcoming group", "great pace leaders"), ("unclear route", "group left early"),
          "Send the route and departure time the night before. Check feedback after two runs.")
)
START = 2025*12+11
PERIODS = range(START, START+12)


def label(period):
    return f"{period//12}-{period%12+1:02}"


def generate():
    rng = random.Random(721)
    volumes = [112, 94, 101, 121, 138, 145, 122, 115, 119, 141, 136, 156]
    for period, count in zip(PERIODS, volumes):
        last = calendar.monthrange(period//12, period%12+1)[1]
        for i in range(count):
            site = rng.choices(list(ROSTER), [34, 26, 22, 18])[0]
            day = rng.randint(1, last)
            problem = None
            if site == "Canal" and period == PERIODS[-1] and rng.random() < .33:
                problem = 0
            elif site == "Ridge" and rng.random() < .21:
                problem = 1
            elif rng.random() < .12:
                problem = rng.randrange(6)
            rating = rng.choices([1,2,3,4], [8,18,47,27])[0] if problem is not None else rng.choices([4,5],[17,83])[0]
            topic = rng.choices(range(6), [10,13,31,29,9,8])[0] if problem is None else problem
            positive = problem is None
            phrases = TOPICS[topic].praise if positive else TOPICS[topic].complaint
            text = rng.choice(phrases).capitalize() + "."
            if topic < 4:
                text += " " + rng.choice(["Stopped by after work.", "Shopping for my first race.",
                                          "I needed a trail pair.", "Back for marathon training."])
                if rng.random() < .48:
                    other = rng.choice([j for j in range(4) if j != topic])
                    text += " " + rng.choice(TOPICS[other].praise).capitalize() + "."
            if positive and rng.random() < .39:
                text += " Thanks to " + rng.choice(ROSTER[site]) + "!"
            yield site, Review(review_id=f"synthetic-{period}-{i}", rating=rating,
                               published=f"{label(period)}-{day:02}",
                               text=None if positive and rng.random() < .08 else text)


def report(records):
    groups = summarize(records, TOPICS, ROSTER, "America/Toronto")
    sites = [None, *ROSTER]
    data = dict(brand="Pacefield Running", sites=["All locations", *ROSTER],
                months=[label(p) for p in PERIODS],
                panels=[[panel(groups, s, p, TOPICS) for p in PERIODS] for s in sites])
    payload = json.dumps(data, separators=(",", ":")).replace("<", "\\u003c")
    return files("reviews").joinpath("dashboard.html").read_text(encoding="utf8").replace("%%DATA%%", payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new output directory")
    dest = parser.parse_args().directory
    rows = list(generate())
    html = report(rows)
    data = dict(origin="synthetic", brand="Pacefield Running",
                reviews=[dict(location=s, **r.model_dump()) for s, r in rows])
    dest.mkdir()
    (dest / "synthetic-reviews.json").write_text(json.dumps(data, indent=2), encoding="utf8")
    (dest / "dashboard.html").write_text(html, encoding="utf8")


if __name__ == "__main__":
    main()
