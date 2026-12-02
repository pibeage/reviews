# Independent acquisition check · 2026-12-02

**Historical scope.** [Personal research](PERSONAL_RESEARCH.md) supersedes the priorities below. Merchant and commercial development is paused.

## Decision

The fastest free test of representative BlackToe data is a **supervised, local review of one store's Business Profile Takeout archive** if the merchant agrees and the use is cleared. No Cloud project or developer credentials for that test. Start with Midtown. Keep the authorized GBP API as the repeatable option and a fallback for incomplete exports. Neither has been validated live. No demonstrated owner-independent route meets the pilot criteria yet. The research does not establish impossibility.

## What Takeout actually supports

[Google's export instructions](https://support.google.com/accounts/answer/3024190) describe account downloads, without promising a complete incoming review history or a stable Business Profile review schema. [Maps (your places)](https://developers.google.com/data-portability/schema-reference/local_actions) concerns the user's own contributions. The business listing spreadsheet and the [GBP API resource](https://developers.google.com/my-business/reference/rest/v4/accounts.locations.reviews) are separate formats.

[Reviewflowz's export walkthrough](https://help.reviewflowz.com/en/articles/13161174-how-to-export-google-reviews-to-excel) documents incoming reviews under Google Business Profile/account-…/location-…/reviews.json. [WashConsole](https://www.washconsole.com/knowledge/importing-reviews) describes additional reviews-001.json and subsequent files. A [merchant report on Google's forum](https://support.google.com/business/thread/414008025/incomplete-json-export-for-business-profile-reviews?hl=en) describes incomplete metadata and missing reviews. This is anecdotal evidence, not a Google guarantee or known universal defect.

| Reported field | Interpretation |
| --- | --- |
| name | accounts/…/locations/…/reviews/… resource, usable for identity |
| starRating | Current star enum, e.g. FIVE |
| createTime, updateTime | Publication and latest modification timestamps |
| comment | Text if supplied |
| reviewReply.comment, reviewReply.updateTime | Current response and date if present |
| reviewer.displayName | Personal data, unnecessary for this pilot |

This supports historical **entries**, not a history of previous ratings, deleted reviews or past edits. We have no merchant archive to confirm actual filenames, wrapper, field presence, completeness or turnaround. Do not promise CSV, instant backfill, a two-minute export or all records.

### Local validation protocol

After written permission and use review, a current authorized operator selects only Google Business Profile in [Takeout](https://takeout.google.com/). Keep all parts on the merchant's secured device. Confirm folder-to-address mapping, collect every review shard for one location and note the managed profile total at export time. In a private terminal without recording run the following with the real folder and contemporaneous count replacing the placeholders.

```
python -m reviews.check_takeout LOCATION_FOLDER --expected COUNT --authorized
```

This offline diagnostic accepts a list or reviews wrapper as hypotheses. It checks resource identity, uniqueness, star enums, UTC creation dates and optional update dates. It counts entries with text and responses across all shards and counts publications in the last 12 complete Toronto months and previous month. It rejects mixed locations, duplicates and oversized inputs. It cannot identify the street address, verify the supplied total or detect omitted records replaced by other records. No import, network, customer text output or database writes. No real archive tested.

Compare a rating-only entry, an edited review, a response and both month boundaries manually. Compare November and the oldest month with the profile. Count matches alone do not guarantee identity or representativeness. If the format differs, share only field names/types and invented examples. If totals diverge check split files, timing, moderation and profile merges. Stop if unresolved. Seek 12 complete months with all star levels and include rating-only entries. Disclose sparse months and review self-selection. A single branch cannot support chain-wide claims.

### Usage conditions

[Google terms](https://policies.google.com/terms) address content owned by others. [Business Profile terms](https://developers.google.com/my-business/content/terms) link the additional profile conditions. A download capability does not transfer customer copyright or clear commercial analysis, redistribution, employee profiling or retention. Verify applicable terms, privacy basis, recipients, retention and deletion before processing. Do not automatically apply the [GBP API cache exception](https://developers.google.com/my-business/content/policies) to independently obtained exports or use Takeout to circumvent API restrictions. No commercial reuse clearance established. Keep real data out of the synthetic demo.

## BlackToe identity audit

| Store | Gemini's claimed Place ID | Claimed count / rating | Independent result |
| --- | --- | --- | --- |
| Midtown | ChIJx1dBpQMzK4gRnaN9Q8M1T9U | 329 / 4.9 | Cached [Birdeye](https://reviews.birdeye.com/blacktoe-running-171565435001613) shows 276 / 4.9 |
| King West | ChIJa55DKt40K4gR3_nQSGJUDTc | 879 / 4.9 | [Toronto Local](https://torontolocal.biz/business/blacktoe-running/) reports 878 / 4.9 on Nov 12 |
| The Well | ChIJydurp6E1K4gRKvrcVVtWJE4 | 146 / 5.0 | No matched count |
| Ottawa | ChIJTX671VcHzkwRGLJ9nNzWUfA | 132 / 4.9 | No matched count |

All four IDs and claimed current counts remain unverified. Exact-ID searches found no corroboration and documented Maps search links did not render verifiable results. [Merchant directions](https://www.blacktoerunning.com/pages/locations) use address text. A Maps URL can fall back to its query. Do not use these IDs for routing. Compare exact addresses in [Google's Place ID Finder](https://developers.google.com/maps/documentation/javascript/examples/places-placeid-finder) or obtain metadata.placeId from an authorized location. GBP resource IDs differ from Places IDs.

The claims sum to 1,486. A difference between directory snapshots does not measure missing reviews. The [Places cap](https://developers.google.com/maps/documentation/places/web-service/reference/rest/v1/places) is five relevance-ranked reviews per place. Conditional on those counts, five per store would cover 0.57–3.79% individually or 20/1,486 = 1.35% combined. Five divided by the chain total misstates per-store coverage. No paid verification attempted.

## Mangrove live check

[API](https://docs.mangrove.reviews/) documents q matching subject or opinion. Three HTTPS GETs to https://api.mangrove.reviews/reviews with limit=5 and q equal to BlackToe, blacktoe and Black Toe each returned HTTP 200 and an empty reviews array. No owner or key. No address-matched record for any store. This name search can miss coordinate-only or differently named subjects. It is not an exhaustive geographic census. [Terms](https://mangrove.reviews/terms) license contributions under CC BY 4.0 with attribution obligations. API software licensing is separate. No further development warranted.

## Open-source audit

Read project documentation and checked public GitHub REST metadata and default-branch commits. All three unarchived and MIT licensed at inspection. Dates indicate activity only. No scraper was run against Google.

| Project | Latest observed commit | Advertised scope and limitation |
| --- | --- | --- |
| [gosom](https://github.com/gosom/google-maps-scraper) | a53d66610 · Nov 28, 2026 | Local listing scraper with optional detailed reviews. Fast mode differs from detailed mode. Complete history and stable pagination unverified. |
| [omkarcloud](https://github.com/omkarcloud/google-maps-scraper) | 7eae38558 · Nov 8, 2026 | Advertises review extraction and a hosted API with a key. Do not assume all advertised features are free local code. |
| [zohaibbashir](https://github.com/zohaibbashir/Google-Maps-Scrapper) | c70248813 · May 18, 2026 | Python/Playwright listing counts and averages. No documented complete dated review corpus. Less recent activity. |

MIT covers software. [Consumer Maps terms](https://www.google.com/help/terms_maps/) restrict copying and bulk downloads. [Platform terms](https://cloud.google.com/maps-platform/terms) separately restrict extraction and derivative use. No transferable Google rights identified. Selector changes, login barriers and incomplete results are risks. Gemini's specific regression and vendor-infrastructure claims were not independently verified.

## Gemini collector review

Static review of the standalone Python and HTML. No external code executed or integrated. Useful ideas include explicit coverage counts, publication windows and distinct source adapters. The mock self-test cannot validate a live listing or export.

- INSERT OR IGNORE freezes edited reviews and replies. Raw IDs lack location scoping. Text-based fallback keys change on edits and can collide for rating-only reviews.
- Metrics deduplicate but JSON/CSV export the original list, overwrite files and lack spreadsheet protection.
- Calendar month arithmetic is sound. Timestamp-to-date conversion loses the local timezone boundary and malformed timestamps can silently fall back to a date prefix.
- Unbounded pagination lacks loop, changing-total and budget checks. A supplied GBP resource is associated with hardcoded Midtown metadata. CLI bearer tokens risk exposure.
- Takeout assumes an API-shaped single file and derives the denominator from the input. Mangrove similarly treats one exact-subject response as the total. Neither establishes independent completeness.
- Google payloads are persisted and exported without a rights gate. Retain the existing isolated GBP workflow. No database or source changes.
