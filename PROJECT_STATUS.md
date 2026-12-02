# Phase 1 · 2026-12-02

## Completed

Existing first-party collection, SQLite updates and CSV/JSON exports preserved. Added a separate lib.reviews adapter with license-preserving JSON output. Real Linux validation retrieved one of one listed reviews for Pazzi without merchant involvement. Pit’sa failed during the CLI attempt. See [DATA_ACQUISITION.md](DATA_ACQUISITION.md) for source conditions, exact coverage, six competitors, costs and reproduction.

All 12 tests passed locally on Linux Python 3.12 and in [Windows and Ubuntu CI](https://github.com/pibeage/reviews/actions/runs/46965930265) on Python 3.11 without skips. CI uses synthetic data only.

## Current priority and limitations

Commercial acquisition remains unvalidated. The successful listing had only one older review. Open collection is single-page, excerpt-only, with mandatory attribution and no automatic retention enforcement. Google collection remains disabled. No licensed supplier agreement, credentials, representative sample or merchant authorization obtained. No later phase started.

## Next decisions

Obtain Tripadvisor Terra rights, review window and price for a restaurant pilot. Test coverage and repeatability before committing spend. If owner-free access is insufficient, assess a signed-in Google Business Profile reporting pilot. Keep database expansion, AI, reports and platform work on hold.
