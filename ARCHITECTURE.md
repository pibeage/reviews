# Phase 1 decisions

Read [BLACKTOE_PILOT.md](BLACKTOE_PILOT.md) for the current Google pilot. It supersedes earlier acquisition priorities. The interactive GBP adapter uses existing record models in memory and never enters the first-party storage pipeline. No outreach, spending or account changes without explicit approval.
Python supplies portable TLS, SQLite, CSV and unittest without extra services. Pydantic 2 enforces an allowlist and strict types. The suite also works with unittest discovery without installing pytest. Playwright adds browser binaries, DOM maintenance and runtime overhead. Consider it only for an explicitly permitted interactive source without a structured feed.

## Contract

Each adapter implements Source.fetch() returning a validated Batch. FileSource and FeedSource share UTF-8 JSON decoding with a 10 MiB cap and reject repeated object keys. HTTPS makes one GET with certificate verification, a 20-second socket timeout and no redirects or retries. Only HTTP 200 application/json is accepted. Use trusted operator inputs only. This CLI has no network isolation for untrusted URLs.

Batch requires origin, source, business and reviews. Business requires business_id and name. Optional category, overall_rating and nonnegative integer total_reviews are source metadata. Reviews require review_id and rating or nonblank text. Optional fields are published, modified and response. Ratings are finite numbers from 1 to 5. Labels are trimmed, case-sensitive strings up to 500 characters. Dates are YYYY-MM-DD or ISO timestamps with seconds and explicit offset, up to six fractional digits. Unknown properties including reviewer profiles fail validation.

## Persistence

The engine checks expected identity before writing. A JSON tuple of origin, source and business ID scopes the SQLite keys. Review IDs must be stable and independent of reviewer identity. Identical IDs with identical normalized content collapse within a batch. Conflicts abort the entire transaction. Different IDs with identical text remain distinct.

SQLite serializes writers. Each successful batch replaces business metadata. Reviews store the latest accepted payload and its UTC collection time. Unchanged rows retain their timestamp. Older or missing modification values cannot overwrite a dated version. Same-day timestamps outrank date-only modification values. Ties or two undated versions use arrival order. Keep precision consistent and submit batches chronologically. No history, cross-source matching or automatic deletions.

Incremental writes accept snapshots or changed records. Downloads have no cursor. Exports use one consistent read transaction, load the selected business into memory and order by review ID. SQLite is minimal local state for Phase 1. No production database or tenant access controls yet.

## Adding an adapter

First document permission, allowed uses, retention, quotas and deletion rules. Reject sources incompatible with persistent storage. Map only allowed fields, validate identity and completeness, add CLI selection and synthetic transport tests. Never advance a future cursor before a successful commit.
