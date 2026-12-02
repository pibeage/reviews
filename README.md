# Review Intelligence

## Personal research (current)

Download [personal.html](personal.html) and open it locally. Choose **View real Midtown example** or search Maps, confirm the branch and enter your observations. No Python installation needed. [Workflow, coverage and restrictions](PERSONAL_RESEARCH.md). The remaining sections describe preserved tools.

## Interactive synthetic demo

After installation run `review-demo demo-output` with a new directory. Open dashboard.html in a browser with JavaScript enabled. Switch location and month or print the current view in landscape. The accompanying synthetic-reviews.json contains all 1,500 fictional inputs. No network, external AI, credentials or customer data. See [acquisition review](ACQUISITION_REVIEW.md) for the separate real-data pilot.

## Collection
Archived option is the [authorized BlackToe Google pilot](BLACKTOE_PILOT.md). Install the gbp extra to include the OAuth configuration test. Live access is unverified.
See [real online collection](DATA_ACQUISITION.md#real-validation-and-reproduction) for the separate review-open command. The instructions below cover review-intel.
Phase 1 collects business-owned feedback from a trusted JSON file or HTTPS endpoint. No Google scraping, paid service, browser, API keys or environment file. The included café and reviews are fictional. See [source restrictions](SOURCES.md) before importing real data.

## Install from the repository root

Use Python 3.11+ and pip. Windows PowerShell requires no activation.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
$env:Path = "$PWD\.venv\Scripts;$env:Path"
```

Linux

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
```

## Verify with synthetic data

```
python -m unittest discover -s tests -v
review-intel collect demo b1 --synthetic --file examples/synthetic.json
review-intel collect demo b1 --synthetic --file examples/synthetic.json
review-intel export demo b1 demo.csv --synthetic --start 2026-01-03 --end 2026-01-03
review-intel export demo b1 demo.json --synthetic
```

On a fresh database expect two inserts, two unchanged reviews, one CSV row and two JSON reviews. The HTTPS integration test needs the OpenSSL CLI and skips if unavailable. Use `python -m reviews.cli` if the installed command is missing.

## Authorized collection

Use only your own direct feedback with documented permission. Match [the example schema](examples/synthetic.json) with origin first-party, a stable source namespace and business ID. Replace the illustrative values below. Keep real files outside the checkout. Choose a private working directory or pass the same `--db PATH` on each command. The default is reviews.sqlite in the working directory.

```
review-intel collect direct venue1 --authorized --file feedback.json
review-intel collect direct venue1 --authorized --url https://example.org/feedback.json
review-intel export direct venue1 period.json --authorized --start 2026-01-01
```

The URL must serve the exact feed schema. A listing page or general business homepage will not work. Do not publish private feedback to make a feed accessible. Use a local file for sensitive inputs. Repeat collect for updates. Supply complete business metadata and complete records for changed reviews. Omitted fields become null. Omitted reviews remain stored.

Filters apply at export to inclusive publication days in UTC, preserving date-only values. Undated reviews appear only without filters. Overall rating and total count are latest source values across all dates. CSV repeats metadata per review and prefixes common formula-like strings with an apostrophe. Import as text in spreadsheet software. JSON preserves raw strings and includes metadata even for empty results. Neither export is an input feed.

## Troubleshooting

Errors omit payloads and return a nonzero exit code. For validation errors check the [field rules](ARCHITECTURE.md), exact identity, duplicate IDs and time zones. For HTTP errors stop and check permissions, status and limits with the feed owner before retrying. Redirects are unsupported. Check write permissions, existing directories, database path and unique output names. Exports never overwrite existing files.
