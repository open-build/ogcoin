# OGCoin 90-Day Exchange Traction Sprint

Last updated: 2026-07-04

Purpose: build enough legitimate usage evidence that future exchange, wallet, marketplace, or data-platform conversations are grounded in facts rather than ambition.

## Guiding Rules

- Do not promise profit, price appreciation, redemption, buybacks, or exchange listings.
- Do not ask the community to spam exchange listing forms.
- Do not raise treasury, liquidity, or grant exposure without policy approval.
- Collect public Stellar `G...` addresses only; never collect secret keys or recovery phrases.
- Publish public records for material treasury, grant, distribution, liquidity, and official routed-payment activity.

## 90-Day Targets

| Metric | Current | 30 Days | 60 Days | 90 Days |
| --- | ---: | ---: | ---: | ---: |
| Authorized trustlines | 5 | 25 | 75 | 100+ |
| Funded OGC holders | 3 | 10 | 20 | 25+ |
| Public grant/sponsorship records | 0 OGC-funded records | 1 | 3 | 5+ |
| Impact checkout transactions | 0 confirmed pilot usage | 1 | 3 | 5+ |
| Public impact reports | 0 monthly reports | 1 | 2 | 3 |
| Liquidity policy reviews | 1 policy | 1 review | 2 reviews | 3 reviews |

## Week 1-2: Setup

- Finish the exchange data room index.
- Draft the legal review request brief.
- Turn the whitepaper draft into a counsel-reviewable document.
- Pick 10-25 known testers and ask them to add trustlines.
- Add a simple private tracker for tester public addresses and consent status using `devdocs/TRUSTLINE_CAMPAIGN_TRACKER.md`.
- Draft the first monthly impact report template.

## Week 3-4: First Evidence

- Validate trustline growth with `python3 tools/ogcoin_console.py --check`.
- Run one reviewed small grant or sponsorship pilot if approved.
- Publish a transparency record for the pilot.
- Publish the first monthly impact report.
- Identify 3-5 Open.Build projects that could use OGC responsibly.

## Month 2: Repeatability

- Expand tester group toward 75 trustlines.
- Publish grant eligibility and review criteria.
- Run 2 additional reviewed public-good grants or sponsorships if approved.
- Test impact checkout flow with real but small OGC amounts if legally cleared.
- Document all operations in the transparency log.

## Month 3: Market Readiness

- Review liquidity policy before any exposure increase.
- Evaluate whether bid-side liquidity or a small pool is appropriate.
- Prepare CoinGecko/CoinMarketCap readiness materials.
- Prepare the first exchange-facing project summary.
- Decide whether smaller Stellar-aware venues are appropriate before major CEX applications.

## Weekly Operating Rhythm

Every Friday:

1. Run `python3 tools/ogcoin_console.py --check --format json`.
2. Record trustlines, funded holders, rating, bids, asks, and pools.
3. Update the traction sprint table.
4. Add any material public activity to the transparency log.
5. Pick the next three concrete actions.

## First Outreach Copy

Use this for known testers only:

> OGCoin is an experimental Stellar asset sponsored by Open.Build for open-source funding and developer education. We are running an opt-in trustline test. If you want to help, add the OGC trustline using https://www.opengreencoin.com/trustline.html and send only your public Stellar `G...` address. Do not send secret keys or recovery phrases. OGC is not an investment promise, equity, redemption right, or salary substitute.
