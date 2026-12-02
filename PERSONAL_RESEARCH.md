# Personal research · 2026-12-02

Open personal.html directly in a modern browser. No installation, accounts, payment, server, background sync or external AI. The analysis works offline. External navigation requires internet.

## Workflow

1. Enter a business and city anywhere, or a standard Google Maps HTTPS share link. Open Maps. For unsupported national domains, search by name and address. Resolve ambiguous results visually. The page does not receive Maps results or verify your choice automatically.
2. Confirm the branch name, street address and city. Record the review source, selection method and date. Optionally enter the listing rating and count from that same source.
3. Read a small sample. Prefer a defined sequence, such as the ten newest visible reviews. Check critical reviews separately to avoid confusing a deliberately selected sample with the overall distribution. Exclude owner replies, names, contact information and duplicates.
4. Enter one observation per line. Use your own words or content you have permission to process. Optional stars precede a vertical bar. Optional +, - or ~ followed by a space sets tone. Examples include `4 | + Helpful staff`, `~ Good quality but slow delivery` and `2 |`. Do not paste an entire page. Check automatic labels and adjust tone and topics under Review classifications.
5. Inspect the sample size, rated subset, listing figures, overlapping topics, tone and questions to check before visiting. Start new research to switch establishments. Reload discards the session.

The 50-entry cap is a usability choice, not a legal threshold. Repeated normalized notes are rejected together with the whole pending batch. Distinct rating-only entries are allowed. Different wording can mask duplicates. Verify one distinct review per observation. English word and phrase matches are approximate. Use English paraphrases or manual classifications for other languages. Ratings alone do not establish tone. Overall tone does not specify sentiment toward every topic. No time trends or staff scoring from small samples.

## Real-world check

[Midtown public listing](https://reviews.birdeye.com/blacktoe-running-171565435001613) matched 2488 Yonge Street, Toronto. On December 2, 2026 the cached Birdeye page displayed 276 Google reviews and 4.9/5. Five comments were visible with relative dates, no reliable individual stars. Read those five and entered independent, de-identified observations into the browser. All five praised service, four described advice or product knowledge and one described several choices. Topics overlap. One account described advice to continue using an existing pair. This is a convenience sample of 1.8% of the displayed total, with no verified recency or representativeness. Current Google totals and stock are unknown.

The built-in example contains only the resulting aggregate counts and our own interpretation. It is a fixed snapshot. It does not re-fetch Birdeye or Google. No reviewer profiles, original comments or employee identities are included.

## Acquisition decision

- [Maps URLs](https://developers.google.com/maps/documentation/urls/guide) support user-directed search without an API key. Normal navigation and reading public feedback do not require merchant authorization. A local page cannot read another origin's tab. No location identity should be inferred solely from a URL slug.
- [Consumer Maps terms](https://www.google.com/help/terms_maps/) address copying separately from mass downloads and bulk feeds. Copying has permissions and applicable intellectual-property-law exceptions. [Google general terms](https://policies.google.com/terms?hl=en-CA) restrict automated access contrary to machine-readable instructions. [Robots](https://www.google.com/robots.txt) has path-specific rules, including exceptions for place and search pages. An allowed path does not license copying or cover every subordinate request.
- A user-triggered browser action or a few visible observations do not inherently amount to bulk downloading. Playwright could navigate or read visible elements, but permission for general-purpose extraction, changing selectors, sorting and unseen pages remain unresolved. No automated scrolling, hidden interfaces, CAPTCHA workarounds or extraction fallback. Stop on restrictions.
- [Canada's Copyright Act §29](https://laws-lois.justice.gc.ca/eng/acts/C-42/section-29.html) recognizes fair dealing for research and private study. Fairness depends on circumstances. Personal purpose alone does not settle every copying or contractual question worldwide. Prefer original notes. Do not republish review content.
- [Places](https://developers.google.com/maps/documentation/places/web-service/reference/rest/v1/places) is a separate developer interface with billing setup and up to five relevance-ranked reviews. Its [terms](https://cloud.google.com/maps-platform/terms) do not govern every ordinary consumer interaction. It is unnecessary for this workflow.
- The [prior open-source audit](ACQUISITION_REVIEW.md#open-source-audit) covers gosom, omkarcloud and zohaibbashir. Local execution or a software license does not solve review completeness or source permissions. No scraper adopted. Mangrove produced no name matches in earlier public tests. Birdeye republication establishes neither a public export interface nor onward rights.

## Privacy and implementation

The standalone file uses in-memory JavaScript and a restrictive content security policy. No fetch, database, cookies, local storage, external assets or network analysis. Clicking an external link opens that service under its own policies. Browser history, extensions, printouts and OS clipboard are outside the tool's control. Session state clears on page hide/show. User strings are rendered as text.

The existing Python engine and monthly dashboard remain intact. They require dated cohorts and include management features. The personal view deliberately accepts undated observations and excludes employee analysis. No personal input enters the legacy pipelines.
