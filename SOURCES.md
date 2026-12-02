# Source decision · 2026-12-02

**Historical scope.** [Personal research](PERSONAL_RESEARCH.md) supersedes the priorities below. Merchant and commercial development is paused.

Read [BLACKTOE_PILOT.md](BLACKTOE_PILOT.md) for the current Google pilot. It supersedes earlier acquisition priorities. The interactive GBP adapter uses existing record models in memory and never enters the first-party storage pipeline. No outreach, spending or account changes without explicit approval.
This is a product eligibility assessment. Confirm current regional terms and the actual agreement before launch.

| Route | Technical capability | Commercial decision |
| --- | --- | --- |
| Google Maps consumer site | A browser can render visible reviews. Dynamic loading, localized dates and unstable selectors complicate completeness. No live extraction attempted. | [Maps additional terms](https://www.google.com/help/terms_maps/) restrict copying and bulk downloads or feeds. Public visibility provides no demonstrated right to build this commercial archive. Disabled. |
| Places API (New) | [Place reviews](https://developers.google.com/maps/documentation/places/web-service/reference/rest/v1/places) returns at most five by relevance, insufficient for history or incremental coverage. | [Maps Platform terms](https://cloud.google.com/maps-platform/terms) restrict extraction, caching and reuse. No archive or reporting rights established. Disabled. |
| Business Profile API | [Approved project](https://developers.google.com/my-business/content/prereqs), OAuth and a verified managed location. [List reviews](https://developers.google.com/my-business/reference/rest/v4/accounts.locations.reviews/list) supports pages up to 50 and update-time ordering. No arbitrary competitor access. | [Content storage policy](https://developers.google.com/my-business/content/policies) limits the performance caching exception to small amounts, secure storage for up to 30 calendar days and no manipulation or aggregation of that stored content. Owner consent alone does not establish rights for this persistent analytics workflow. Seek written clearance or evaluate a separate compliant design. Archival use disabled. Interactive pilot conditional on approval. |

## First-party pilot gate

Only accept direct feedback controlled by the business. Do not repackage restricted platform data as a file or feed. The authorization flag records an operator choice in the data namespace and cannot verify rights. Keep evidence outside GitHub. Confirm authorized purpose, collection frequency, commercial processing, storage, exports, recipients and deletion deadlines. Obtain separate clearance before AI processing or benchmarking.

Remove identifying information upstream, including inside text and replies. IDs must be opaque. Free text is not automatically redacted. Restrict file access and use encrypted storage. Use a dedicated database per pilot so the whole database, exports and backups can be removed under the agreed retention process. Do not onboard data requiring unsupported controls. Review applicable privacy law, including [Canadian retention guidance](https://www.priv.gc.ca/en/privacy-topics/privacy-laws-in-canada/the-personal-information-protection-and-electronic-documents-act-pipeda/p_principle/principles/p_use/).

Stop on access denial or throttling. Honor provider limits and Retry-After before any manual retry. No automated retry, challenge bypass or credential collection.
