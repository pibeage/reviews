# Phase 1 · BlackToe pilot · 2026-12-02

## Completed

General-purpose, multi-location business intelligence is the product direction. Added interactive Google Business Profile discovery and read-only, in-memory review normalization for Midtown and King West. See [BLACKTOE_PILOT.md](BLACKTOE_PILOT.md) for all four stores, secondary counts, permissions and the live validation protocol. First-party and open-license collectors preserved.

All 17 tests passed locally on Linux and in [Windows and Ubuntu CI](https://github.com/pibeage/reviews/actions/runs/46967723933) without skips. Google responses and sign-in are simulated. No real BlackToe reviews collected. Historical coverage and previous-month count are unknown.

## Current work and blockers

Validate Midtown first, or King West if approved first. Merchant authorization, verified location, approved Google project, local Desktop OAuth setup and confirmation of permitted transient reporting remain outstanding. No paid service, outreach or business account changes. No archive, export or analytics for Google content.

## Next decisions

Decide whether to request a supervised pilot. After authorization reconcile counts and publication dates against the managed profile. Confirm downstream reporting rights before expanding scope. Tripadvisor is deprioritized and lib.reviews development discontinued. Earlier restaurant research is historical. No later phase started.
