# BlackToe Running · Google review acquisition pilot

**Historical scope.** [Personal research](PERSONAL_RESEARCH.md) supersedes the priorities below. Merchant and commercial development is paused.

Synthetic analytics and reports are authorized in parallel. See [current acquisition review](ACQUISITION_REVIEW.md) before any real pilot.
Decision as of 2026-12-02. Start with **Midtown**, then King West, through an authorized Google Business Profile (GBP) session. Both require the same permissions. Midtown has the clearest address-matched Google source attribution on Birdeye. King West may have more volume. Neither is authorized yet. Use whichever BlackToe approves first.

**Live pilot blocked.** No BlackToe review records were retrieved by the adapter. Counts within the requested periods, missing records, location verification and latest Google publication dates are unknown for every store. Zero collected does not mean zero published. No purchases, outreach, consent grants or account changes took place.

## What is publicly corroborated

[BlackToe's store directory](https://www.blacktoerunning.com/pages/locations) confirms all addresses and links to Google Maps directions by destination text. Those links do not establish verified profiles, Place IDs or GBP location IDs. Figures below are secondary snapshots, not current Google totals.

| Store and address | Google evidence | Birdeye | Yelp |
| --- | --- | --- | --- |
| King West · 95 Bathurst St, Toronto | [Toronto Local](https://torontolocal.biz/business/blacktoe-running/) reports 4.9/5 and 878 Google reviews checked Nov 12, 2026. [Loc8NearMe](https://www.loc8nearme.com/ontario/toronto/blacktoe-running/6855935/) shows September 2026 entries, origin unconfirmed. | [Address match](https://reviews.birdeye.com/blacktoe-running-163943118617453), zero on that page. Do not substitute for Google. | Unverified |
| Midtown · 2488 Yonge St, Toronto | Google source attribution via Birdeye. No independent current total. | [Address match](https://reviews.birdeye.com/blacktoe-running-171565435001613), 4.9/5, 276 attributed to Google. Five visible samples labeled 9–10 months ago on a cached page. Relative dates cannot establish exact months or freshness. | Unverified |
| The Well · 486 Front St W, Toronto | Directions link only. Profile, count and dates unconfirmed. | No address-matched result found | Unverified |
| Ottawa · 427 Richmond Rd, Ottawa | Directions link only. Profile, count and dates unconfirmed. | No address-matched result found | Unverified |

Yelp blocked research access via robots rules. No workaround attempted. Missing search results do not prove absence. [Shop](https://shop.app/products/7576347803723/asics-superblast-3) displays product ratings for BlackToe. Product, ecommerce and physical-store feedback have different denominators. No location attribution or commercial collection right established. Never sum mirrored Google reviews across directories.

## Route selection

- [Consumer Maps](https://www.google.com/help/terms_maps/) restricts copying and bulk downloads. No authorized browser collection established.
- [Places](https://developers.google.com/maps/documentation/places/web-service/reference/rest/v1/places) needs a key and billing, without owner OAuth. At most five reviews by relevance, no year of history. [Platform terms](https://cloud.google.com/maps-platform/terms) restrict extraction, caching and creation of derived content. No paid lookup attempted.
- [Birdeye API](https://support.birdeye.com/en/articles/12654012-how-do-i-embed-reviews-from-birdeye-on-our-business-website-using-the-birdeye-api) documents embedding using the customer's business ID and API key. A public page proves neither a BlackToe subscription nor access to Google records through that API. Confirm subscription, coverage, cost and onward rights before consideration. [Terms §§1.2, 1.5](https://birdeye.com/terms/) preserve third-party obligations. No public scraping or licensing route established.
- [Yelp partner APIs](https://docs.developer.yelp.com/docs/yelp-partner-apis) require a contract and endpoint access. Owner requirements, pricing, history and commercial reporting rights for this pilot unconfirmed. No licensed directory feed identified.
- [GBP reviews.list](https://developers.google.com/my-business/reference/rest/v4/accounts.locations.reviews/list) offers paginated reviews of a verified, managed location, up to 50 per page. [No API fee](https://developers.google.com/my-business/content/pricing). At the secondary counts above, roughly 6 Midtown or 18 King West review requests at full pages plus account and location discovery. Setup and approval time are the main costs.

## Permission and setup checklist

1. Obtain written BlackToe approval for a named store, account/location discovery, interactive retrieval and transient coverage checks. Confirm it has a verified profile and identify a current [owner or manager](https://support.google.com/business/answer/3403100). Prefer that person operating the pilot locally. Past employment conveys no authority. No password sharing, ownership transfer or invitation to the developer is required for that route.
2. Check whether an eligible Google Cloud project already has GBP access. For a new application follow [prerequisites](https://developers.google.com/my-business/content/prereqs), including organization setup, a managed profile verified and active for 60+ days with a representative website, and an applicant email listed as owner/manager. Submit the project number through the linked Basic API Access form. Confirm approval and nonzero quota. API project approval is distinct from login and store verification.
3. Follow [Google setup](https://developers.google.com/my-business/content/basic-setup) for required service enablement. This adapter calls My Business Account Management v1, My Business Business Information v1 and Google My Business v4. A project administrator configures the consent screen, audience and allowed pilot user, then creates a [Desktop OAuth client](https://developers.google.com/identity/protocols/oauth2/native-app). Check Workspace restrictions and [verification requirements](https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification) before distribution. No service account or Maps API key.
4. The operator authorizes `https://www.googleapis.com/auth/business.manage`. **This scope grants management powers beyond reading.** The adapter issues only GET requests to the three documented resources. Browser sign-in uses PKCE and a local loopback callback. Use only trusted client JSON downloaded directly from Google, outside the checkout. No credentials, tokens, account IDs, screenshots or review payloads in chat or Git. Revoke app access after the pilot.
5. Confirm the operating arrangement and transient checks comply with [GBP terms](https://developers.google.com/my-business/content/terms) and [policies](https://developers.google.com/my-business/content/policies) before running. Reporting for authorized listings is expressly contemplated. Performance caching is limited, secure, at most 30 calendar days, without manipulation or aggregation of stored content. Do not treat short retention or owner consent as blanket permission. Obtain clarification where necessary, especially before commercial analytics, saved metrics, AI, exports or unattended access. No such downstream use is approved here. Do not resell indirect project access or require end clients to obtain projects for our service. An existing internal BlackToe project is an option only for its own internal pilot.

## Run after approval only

Use the README virtual environment and an interactive private terminal without session recording.

```
python -m pip install ".[gbp]"
review-gbp midtown --client /private/path/client.json --authorized
```

Replace the path with the local Desktop client file. The flag is an attestation, not a grant of rights. Select the authorized account and confirm the store. Use king-west only with separate approval. Account names appear locally. Discovery reads storefront metadata for the selected account. Only the matched store's reviews are requested. Close the terminal and clear scrollback after inspection.

[Accounts](https://developers.google.com/my-business/reference/accountmanagement/rest/v1/accounts/list) and [locations](https://developers.google.com/my-business/reference/businessinformation/rest/v1/accounts.locations/list) resolve the store alias to accounts/{id}/locations/{id}. A missing, differently formatted or ambiguous address stops the pilot. Never guess IDs. [Review schema](https://developers.google.com/my-business/reference/rest/v4/accounts.locations.reviews) maps IDs, stars, optional comment and reply, creation and update times to existing validated models. Reviewer fields are excluded by a partial-response request. Free text may still contain personal information.

## Coverage protocol

Use the previous 12 **complete calendar months** in America/Toronto. For a December 2026 run this means Dec 1, 2025 through Nov 30, 2026, with November tracked separately. Date boundaries roll at local midnight. Use creation time, including for edited or rating-only reviews. Fetch all pages because update ordering does not isolate publication periods. Rows outside the period are discarded after checking IDs and dates.

The adapter returns structured review rows in memory. Only coverage is printed, including pages, source total and overall rating, unique count, period counts, earliest/latest in-window days and number of months observed. No database, file export, payload logging, refresh-token storage or scheduled access. The terminal and OS remain the operator's responsibility.

Compare the source total against the live managed profile and inspect November manually with the authorized operator. Repeat once with permission to check stability. Matching counts are evidence of reconciliation, not a point-in-time guarantee. Deleted, moderated or hidden reviews may be unavailable. A month with no visible entries does not prove a collection gap. Never infer historical overall ratings from today's total.

The pilot stops on duplicate IDs, missing dates, changing totals, count mismatch, unexpected resources, page loops, HTTP errors or 100 requests. No redirects or automatic retry. Requests are spaced one second apart. On 401/403 verify role, project approval, consent and store verification. On 429 stop and honor the provider limit. Response masks, live field presence, exact address formatting and OAuth are unverified against BlackToe. A missing total is treated as unknown.

## Product gate

Real-data analytics remains on hold. After coverage and rights validation, keep location, period, volume, rating, trends, sentiment, recurring issues and recommendations generic. Configure fitting, service, stock, wait times, delivery and community events as retail topics. Separate ecommerce from store attribution. Require privacy review, minimum evidence and human confirmation for employee recognition. Avoid employee rankings and automated personnel decisions.

**First decision for the project owner:** whether to seek a one-store read-only pilot from BlackToe. Ask only whether a current Midtown manager can participate and whether an approved project exists. No credentials needed for this decision.
