# Can we sell restaurant review reports without owner onboarding?

**Historical scope.** [Personal research](PERSONAL_RESEARCH.md) supersedes the priorities below. Merchant and commercial development is paused.

Historical research only. [BlackToe pilot](BLACKTOE_PILOT.md) supersedes the restaurant strategy and decision gate.
Decision record · 2026-12-02 · Phase 1 only

**A real identifier-to-review export works. A reliable supply of recent restaurant reviews at commercial scale remains unproven.** Start with a direct Tripadvisor Terra licensing inquiry. Keep ownership of the adapter and buy rights from the publisher only if the numbers work. If Google coverage matters more than avoiding onboarding, evaluate an owner-connected, on-demand Business Profile tool separately. Do not build a general Maps scraper or promise competitor coverage.

## Evidence standard

“Documented” means a publisher describes a capability or condition. It does not guarantee delivery. Only the lib.reviews trial below was exercised. Inferences and unknowns are labeled. No private agreements, quotes, customer accounts or vendor services were obtained. This assessment uses public documentation, primarily for a Canadian operator. Check the governing entity, region, current contract, privacy obligations and downstream rights before selling. Public access, robots permission, API access, owner authorization and commercial reuse are separate questions.

## Competitors

| Provider | Documented collection and owner involvement | Independent implementation, gaps and rights |
| --- | --- | --- |
| [Dishboard](https://www.mydishboard.com/en) · [Google connection](https://www.mydishboard.com/responder-resenas-google-restaurantes) | Restaurant links its Google Business Profile. QR/NFC encourages new reviews. | GBP API is a plausible inference. Exact transport, initial backfill, owner-free previews, negotiated rights and acquisition cost unknown. Replicate an approved connected workflow only. This assessment concerns mydishboard.com, not the recipe-costing namesake. |
| [Birdeye](https://support.birdeye.com/en/articles/13768301-google-review-access-change-what-it-means-and-what-to-do) · [terms §1.2](https://birdeye.com/terms/) | Explicitly describes connected GBP API and page scraping for unconnected locations. Reports a login-related disruption and apparent reversal. Places fallback was under evaluation. | Strong evidence of technical fragility. No evidence of a transferable scraping license or particular browser stack. Terms disclaim control over third-party sites. Only the approved integration is a candidate. |
| [ReviewTrackers](https://www.reviewtrackers.com/blog/reviewtrackers-opentable/) · [partners](https://www.reviewtrackers.com/partner-integrations/) · [terms](https://www.reviewtrackers.com/terms-service/terms-of-service/) | Partnership brings Google/Facebook feedback and reporting into OpenTable for restaurants. | Distribution through OpenTable does not prove an inbound OpenTable data license. Per-source transport, owner-free reads, backfill and onward rights unknown. Requires our own integrations or partner agreement. |
| [Reputation admin guide](https://go.reputation.com/hubfs/Training/Guides/Admin_User_Guide.pdf) | Location URLs configure collection, usually daily. Connected Google/Facebook can be near real time. Credentials or API connections support posting. | Posting requirements do not establish read requirements. URL-only mechanism, source-by-source ownership requirements, retention rights and history unknown. Replicate location mapping, obtain separate access. |
| [Outscraper](https://outscraper.com/google-maps-reviews-scraper/) · [terms](https://outscraper.com/terms-of-service/) | Markets Maps scraping with sorting, filtering and exports without a listed GBP connection step. | Owner-free collection inferred. Internal browser/network method, completeness and upstream reuse license unverified. Paying for extraction does not resolve Maps restrictions. |
| [Apify Compass Actor](https://apify.com/compass/google-maps-reviews-scraper) · [terms §5–6](https://docs.apify.com/legal/general-terms-and-conditions) | Hosted scraper accepts place URLs. No owner connection in the advertised flow. Apify is a marketplace and other Actors differ. | Exact extraction stack and historical completeness unverified. Customer bears responsibility for data legality. Own browser automation only on permitted sites. |

No public evidence reviewed establishes a sublicensable archive or reporting right from any of these six. Internal per-location costs for the four management suites are unknown. Subscription prices would include unrelated services. Scraper benchmarks below are customer charges.

## Three distinct Google routes

| Route | Coverage and restrictions | Narrow product decision |
| --- | --- | --- |
| [Consumer Maps additional terms](https://www.google.com/help/terms_maps/) | Public pages, variable loading, ordering and sign-in behavior. Copying exceptions are limited. Bulk downloads and feeds are restricted. No commercial collection permission established. | A human following a listing link is possible. One-time extraction, screenshots or deleting the text after parsing do not establish extraction rights. No browser adapter. |
| [Maps Platform terms §3.2.3](https://cloud.google.com/maps-platform/terms) · [Places policies](https://developers.google.com/maps/documentation/places/web-service/policies) · [fields](https://developers.google.com/maps/documentation/places/web-service/reference/rest/v1/places) | Key and billing, no merchant OAuth. At most five relevance-ranked reviews, no history pagination. Extraction, caching and creating content from Maps content are restricted, subject to service-specific exceptions. | Consider live attributed display under applicable policies, including Google and author attribution. Place IDs may be stored. Five reviews cannot substantiate monthly metrics. In-memory summaries or retained derived scores are not cleared. |
| [Business Profile policies](https://developers.google.com/my-business/content/policies) · [prerequisites](https://developers.google.com/my-business/content/prereqs) · [reviews.list](https://developers.google.com/my-business/reference/rest/v4/accounts.locations.reviews/list) | Approved project, OAuth and verified owned or authorized location. Pages of up to 50, update-time ordering, count and average. Policy expressly includes reporting for managed listings. No arbitrary competitor reads. | Most promising Google route with owner involvement. Evaluate signed-in, user-triggered retrieval and display of source-provided ratings/counts and reviews for that client alone. No archive, onward API, unattended client access or account changes. |

GBP's limited performance-cache exception requires secure temporary storage for at most 30 calendar days and prohibits manipulation or aggregation of that stored content. It is not a general 30-day analytics license. The rule specifically addresses stored content. Neither a blanket ban on reporting nor blanket permission for transient calculations follows. Seek written confirmation for period calculations, saved reports, emailed PDFs, AI processing, scheduled reads and derived metrics. Respect manual sign-in, transparency, revocation and project-access restrictions. Do not require clients to provision projects to route around policy. Observe [project quotas](https://developers.google.com/my-business/content/limits) before any pilot.

## Alternatives and acquisition economics

USD illustrations per location. Exclude taxes, engineering, support and compute unless stated. Assume 1,000 historical reviews and 50 new per month for comparison only. Fees and free allowances are shared across usage, never assume a fresh allowance per business.

| Route | Estimated acquisition cost | Trade-off |
| --- | --- | --- |
| lib.reviews | $0 source fee for a modest read. Two requests per trial. Local compute and bandwidth only. | No owner. Commercial reuse under license. Sparse coverage, excerpts and no SLA. |
| [GBP](https://developers.google.com/my-business/content/pricing) | $0 API fee. At least 20 pages for 1,000, plus discovery and repeat reads. Illustrative 15 minutes onboarding at $30/hour costs $7.50 once. | Broad managed history. Approval, consent and reporting design required. |
| [Places pricing](https://developers.google.com/maps/billing-and-pricing/pricing) · [SKU fields](https://developers.google.com/maps/documentation/places/web-service/data-fields) | Details Enterprise + Atmosphere, 1,000 monthly free calls then $25/1,000 first paid tier. $0.025 per paid lookup or $0.75 for 30, excluding search. | Small biased sample, unsuitable even if free. |
| [Outscraper](https://outscraper.com/pricing/) | First 500 free, then $3/1,000 through 100,000, then $1/1,000. Mid-tier marginal $3 backfill and $0.15/month for exactly 50 billed. | Re-fetches raise cost. No rights established. |
| [Apify Compass](https://apify.com/compass/google-maps-reviews-scraper) | Advertised floor $0.30/1,000, implying $0.30 and $0.015 respectively at that rate. Plan, events and minimums can raise effective cost. | No guaranteed effective price, completeness or reuse rights. |
| [Tripadvisor Terra](https://docs.terra.tripadvisor.com/docs/overview) · [reviews endpoint](https://docs.terra.tripadvisor.com/reference/locationreviewsget) | Quote required for rights and history. [Marketing](https://www.tripadvisor.com/business/solutions/hotels/terra-content-api-top) advertises first 1,000 calls free. Do not budget this as an analytics license. | Best restaurant-specific lead. Location ID, body, rating and replies. Contract limits pool to latest N or last M months. Filters cannot widen it. Read access appears partner-key based. Confirm no merchant opt-in. [Management kit](https://docs.terra.tripadvisor.com/docs/reptuation-management-kit) is separate. |
| [Trustpilot Insights](https://developers.trustpilot.com/data-solutions-get-started/) · [API](https://developers.trustpilot.com/data-solutions-api) | Commercial access and rights quote required. | All service reviews by business unit versus latest five for Display. No individual merchant step evident in this API. Domain/brand may span venues. Better candidate beyond restaurants. |
| [Yelp partner APIs](https://docs.developer.yelp.com/docs/yelp-partner-apis) | Contract and endpoint approval. Price, history and owner requirements unknown. | Relevant local listings. Ask for a licensed feed and deletion sync. Do not substitute research datasets without commercial rights. |
| Direct feedback or authorized booking/POS integration | $0 source fee for existing local exports under direct rights. Provider fees and onboarding vary. | Exact location and controlled provenance, but requires cooperation and cannot reconstruct other platforms. |

For a license, divide monthly minimum by **covered paying venues**, then add overage, onboarding amortization and support. A hypothetical $500 minimum costs $50/venue at 10 or $5 at 100 before other costs. This is a sensitivity example, not a supplier quote. A bulk dataset needs chain of title, refresh cadence and a deletion feed. A repository license on scraper code does not license scraped reviews.

## Real validation and reproduction

[lib.reviews terms](https://lib.reviews/terms) expressly permit responsible downloading and mining subject to site rules, licensing and modest resource use. [Robots](https://lib.reviews/robots.txt) disallowed /api/ at test time. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) permits commercial use. Keep username beside each contribution, source permalink, license, notices and description of changes. License shared adaptations compatibly and impose no extra restrictions on the licensed material. Separately assess quoted third-party text, media, privacy and any adapted report. Metadata is primarily CC0 with possible external exceptions. No blanket rights to every element. Review each pilot item before sharing.

After installation, from a private directory, for occasional individual checks only:

```
review-open https://lib.reviews/pazzi-italian-slow-food pazzi.json --accept-by-sa
```

The item slug alone also works. Do not schedule, parallelize or run in bulk. Check current terms before use. Stop on denial, throttle or policy changes. No login, owner involvement, paid vendor, index crawl or API path.

| Linux live check on 2026-12-02 | Observed outcome |
| --- | --- |
| [Pazzi - Italian slow food](https://lib.reviews/pazzi-italian-slow-food) | Module CLI with slug fetched robots and item HTML. Reopened normalized JSON. One unique review of one listed, 4/5, displayed date 2023-03-20, 659 characters including title, attribution, license, permalink and collection time present. No recent feedback. |
| [Pit’sa](https://lib.reviews/pitsa) | Exploratory HTML parsed locally and advertised one review. Installed CLI attempt returned HTTPError with status then unrecorded. No successful end-to-end export claimed. Added HTTP status reporting. |

These were selected known listings, not a representative coverage sample. One successful HTTP workflow does not establish availability or update reliability. Source counts describe only that site. Text is the displayed excerpt, possibly truncated or translated. Date is the rendered byline day, without time zone or independently verified creation history. Category, reply and edit time unavailable. No real payloads, usernames or snapshots committed. Temporary live files removed after verification.

## Technical choices

The adapter implements fetch(), extends Batch and Review for attribution and reuses JSON export. It checks the exact observed robots rules, waits three seconds, requests one canonical HTTPS item without redirects or retries, caps each response at 2 MB and checks item identity, IDs, bylines, stars and unique count. Unexpected markup, multilingual variants, pagination or conflicting duplicates may stop collection. It cannot detect inaccurate source totals. No SQLite writes, cursor or CSV for this source. Review text and mandatory attribution remain in the local export until manually deleted. Protect it and delete promptly.

Static HTML plus JSON-LD and lxml avoid executing scripts or fetching embedded resources. Use Playwright only for an expressly permitted dynamic source, with bounded navigation, stable IDs, explicit pagination checks, request budgets and immediate stop on challenges. Browser binaries, rendering and selector drift add cost. Prefer supported APIs with deletion signals and contractual coverage guarantees. Never use a browser as a fallback after access denial.

For a future transient report, fetch only the authorized location and period into memory. Disable payload logging, tracing, disk caches, backups and external model calls. Show source-provided values and attribution in-session. Discard content on completion or error. Persist only operational metadata allowed by contract. Recompute prior periods when the source window permits. Persist metrics, derived text or downloadable reports only under explicit rights. Removing raw storage reduces exposure but does not cure collection or derivative-use restrictions.

## Decision gate

1. Request Terra terms and a quote for 10 and 100 Canadian restaurants. Ask for owner-free read access by location, at least 12 months across languages, edit/deletion handling, attribution, commercial client reports, transient calculations, retained aggregates, AI processing and competitor use. Ask for a sample and volume caps. No outreach sent.
2. Before buying, preselect 20 Toronto restaurants across chains and independents. Measure exact location matches, reviews in the past 90 days, complete months, inaccessible records and cost per usable venue. Reconcile two permitted reads and report partial windows. Proposed pilot threshold for monthly reporting is 16 of 20 matches with at least 10 reviews in 90 days and complete period coverage. Validate this threshold against customer needs.
3. If coverage, economics or rights fail, prioritize one owner-connected GBP pilot after approval and clarification. If neither route qualifies, narrow the product to authorized direct feedback or change vertical. No later phase until a repeatable source passes.
