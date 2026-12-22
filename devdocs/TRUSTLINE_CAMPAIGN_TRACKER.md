# OGCoin Trustline Campaign Tracker

Last updated: 2026-07-04

Purpose: run the first opt-in tester campaign without collecting secrets or making investment claims. The goal is to grow from 5 authorized trustlines to 25 known, opted-in testers as the first exchange-readiness traction milestone.

## Campaign Target

| Metric | Current | First Target |
| --- | ---: | ---: |
| Authorized trustlines | 5 | 25 |
| Funded holders | 3 | 10 |
| Known tester outreach list | 0 tracked privately | 25 |
| Public campaign claims | Conservative | No investment or listing promises |

## Public-Safe Outreach Copy

> OGCoin is an experimental Stellar asset sponsored by Open.Build for open-source funding and developer education. We are running an opt-in trustline test. If you want to help, add the OGC trustline using https://www.opengreencoin.com/trustline.html and send only your public Stellar `G...` address. Do not send secret keys or recovery phrases. OGC is not an investment promise, equity, redemption right, or salary substitute.

## Private Tracker Setup

Do not commit tester contact details, private notes, or unpublished public addresses. Use a gitignored local file:

```bash
cd /Users/greglind/Projects/Buildly/open-build/ogcoin
mkdir -p .ogcoin-campaigns
cp devdocs/TRUSTLINE_CAMPAIGN_TRACKER_TEMPLATE.csv .ogcoin-campaigns/trustline_campaign_2026-07.csv
```

Then fill only the local `.ogcoin-campaigns/...csv` file.

## Tracker Columns

| Column | Meaning |
| --- | --- |
| `tester_id` | Local identifier, for example `tester-001`. |
| `contact_name` | Private contact label. Do not publish without consent. |
| `contact_method` | Email, Signal, Slack, GitHub, etc. |
| `public_address` | Stellar public `G...` address only. Never enter an `S...` secret. |
| `consent_status` | `not_contacted`, `invited`, `opted_in`, `declined`, or `do_not_contact`. |
| `invited_at` | `YYYY-MM-DD` date. |
| `trustline_status` | Leave blank; local checker can report this. |
| `funded_status` | Leave blank unless a reviewed distribution happens. |
| `notes` | Private operational notes. No secrets, payroll data, or sensitive claims. |

## Validate The Campaign

Use the local checker:

```bash
python3 tools/trustline_campaign_status.py .ogcoin-campaigns/trustline_campaign_2026-07.csv
```

The checker masks addresses by default. To show full public addresses locally:

```bash
python3 tools/trustline_campaign_status.py .ogcoin-campaigns/trustline_campaign_2026-07.csv --show-addresses
```

## Weekly Campaign Rhythm

Every Friday:

1. Add new opted-in testers to the private tracker.
2. Run `python3 tools/trustline_campaign_status.py .ogcoin-campaigns/trustline_campaign_2026-07.csv`.
3. Run `python3 tools/ogcoin_console.py --check --format json`.
4. Record aggregate counts in `devdocs/EXCHANGE_READINESS_STATUS.json`.
5. Publish only aggregate progress unless testers explicitly consent to public attribution.

## Distribution Safety

Do not send OGC just because someone submits an address. Before any distribution:

- confirm the account exists;
- confirm the OGC trustline exists;
- confirm the person opted in;
- review eligibility and amount;
- dry-run the distribution;
- sign manually from the approved distribution wallet;
- publish a transparency record after the transaction settles.

