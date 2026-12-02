# Phase 1 · 2026-12-02

## Completed

Installable local collector, two input adapters, normalized records, scoped deduplication, transactional incremental updates, publication filters and CSV/JSON exports. Linux Python 3.12.16 with Pydantic 2.13.4 passed all nine unittest cases including loopback HTTPS. Installed using preinstalled build tools and dependencies offline. Installed CLI verified two inserts, two unchanged on repeat, two JSON reviews and one filtered CSV row. All data was synthetic.

[GitHub Actions](https://github.com/pibeage/reviews/actions/runs/46963046049) confirmed installation, nine tests with no skips and CLI smoke checks on Windows and Ubuntu using Python 3.11.


## Current work and limitations

Pilot validation remains open. No live business data or third-party platform tested. Google is blocked for the intended use per SOURCES.md. No feed authentication, pagination, deletion sync, free-text redaction or automated retention.

## Decisions and next steps

1. Select a restaurant with direct feedback and documented rights. Agree on stable IDs, rating scale, update semantics, deletion and retention. Use a local file if private.
2. Reconcile two permitted snapshots against the owner's counts, edits and date boundaries. Check exported data and exercise deletion before expanding scope.
3. Decide whether the pilot needs an authenticated adapter or cursor. Keep later phases on hold.
