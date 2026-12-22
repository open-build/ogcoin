# OGCoin Payroll Pilot Readiness

Last updated: 2026-07-06

Purpose: make OGC usable for a small, compliant compensation-adjacent pilot without replacing required payroll, collecting secrets, or publishing private worker data.

This is an operations checklist, not legal, tax, payroll, labor, sanctions, or immigration advice. Use it to prepare materials for counsel and payroll review.

## Recommended Starting Position

Do not use OGC as base salary or required wages yet.

The cleanest first step is an optional supplemental OGC award for a very small group of already-paid contributors, employees, or contractors. Ordinary fiat payroll or invoices should remain intact. OGC should be opt-in, documented, valued in USD at the time of payment, and reviewed before any transaction is built.

## Why This Path

- IRS guidance treats virtual currency paid by an employer as wages for employment tax purposes when it is remuneration for services; fair market value is measured in U.S. dollars at receipt and may trigger withholding and reporting.
- U.S. wage rules still require minimum wage, overtime, and recordkeeping where applicable.
- Overseas workers add local labor law, currency, tax, worker classification, and sanctions-screening questions.
- OGC currently has thin market data, so routine wage valuation is still weak.
- Direct payroll, grants, refunds, and treasury disbursements are excluded from the 95/5 impact split.

## Pilot Scope

Start with:

| Control | Pilot Limit |
| --- | --- |
| Recipients | 1 to 3 known people |
| Relationship types | Employee supplemental award, contractor bonus, or reviewed grant |
| Payment role | Distribution or grant wallet, not issuer |
| Amount | Small fixed OGC amount, reviewed before sending |
| Required fiat compensation | Preserved through ordinary payroll or invoice rails |
| Consent | Written opt-in required |
| Public disclosure | Aggregate transparency record only; no private worker data |
| Market claims | No profit, listing, redemption, salary, or liquidity promises |

## Required Before A Payment

Each recipient needs:

1. Public Stellar `G...` address only.
2. Active OGC trustline with enough capacity.
3. Written opt-in consent and risk acknowledgment.
4. Worker classification review: employee, contractor, grantee, or other.
5. Country and local-law review status.
6. Tax form or withholding status appropriate to the person and relationship.
7. Sanctions screening status.
8. USD valuation basis for the OGC amount at payment time.
9. Confirmation that ordinary fiat compensation is not being reduced or replaced.
10. Internal approval and public-safe record plan.

## Private Recipient Tracker

Keep payroll and worker data out of the public repo. Use a gitignored local file:

```bash
cd /Users/greglind/Projects/Buildly/open-build/ogcoin
mkdir -p .ogcoin-payroll
cp devdocs/PAYROLL_PILOT_RECIPIENT_TEMPLATE.csv .ogcoin-payroll/payroll_pilot_2026-07.csv
```

Fill the local `.ogcoin-payroll/...csv` file, then run:

```bash
python3 tools/payroll_pilot_check.py .ogcoin-payroll/payroll_pilot_2026-07.csv
```

The checker masks addresses by default, checks account and trustline status, and reports blockers. It does not sign, submit, create XDR, move funds, or read secret keys.

## Approval Gate

Do not build or sign a payment until all of these are true:

- payroll/counsel review says the selected payment type is acceptable;
- each recipient row passes the local checker;
- ordinary fiat wages or invoices are preserved;
- a USD value record exists for the exact payment time;
- a public-safe transparency record has been drafted;
- the signer understands which wallet is being used and why.

## First Pilot Workflow

1. Select one low-risk recipient.
2. Confirm ordinary fiat compensation remains unchanged.
3. Collect public `G...` address only.
4. Ask the recipient to add the OGC trustline from `https://www.opengreencoin.com/trustline.html`.
5. Record consent and review status in `.ogcoin-payroll/payroll_pilot_2026-07.csv`.
6. Run `python3 tools/payroll_pilot_check.py .ogcoin-payroll/payroll_pilot_2026-07.csv`.
7. Have counsel/payroll approve the specific row and payment purpose.
8. Build a direct OGC payment from the approved distribution or grant wallet only after approval.
9. Sign manually.
10. Add a public transparency record with aggregate purpose, amount, wallet, and transaction hash, without names, emails, payroll details, or private notes.

## Official Starting Points

- IRS virtual currency FAQ: `https://www.irs.gov/individuals/international-taxpayers/frequently-asked-questions-on-virtual-currency-transactions`
- IRS digital asset reporting overview: `https://www.irs.gov/newsroom/taxpayers-need-to-report-crypto-other-digital-asset-transactions-on-their-tax-return`
- IRS worker classification: `https://www.irs.gov/businesses/small-businesses-self-employed/independent-contractor-self-employed-or-employee`
- IRS payments to nonresident aliens: `https://www.irs.gov/individuals/international-taxpayers/federal-income-tax-withholding-and-reporting-on-other-kinds-of-us-source-income-paid-to-nonresident-aliens`
- IRS persons employed abroad by a U.S. person: `https://www.irs.gov/individuals/international-taxpayers/persons-employed-abroad-by-a-us-person`
- DOL FLSA overview: `https://www.dol.gov/agencies/whd/flsa`
- DOL wage recordkeeping: `https://www.dol.gov/general/topic/wages/wagesrecordkeeping`
- OFAC virtual currency guidance: `https://ofac.treasury.gov/additional-ofac-resources/ofac-information-for-industry-groups`
- FinCEN virtual currency guidance: `https://www.fincen.gov/resources/statutes-regulations/guidance/application-fincens-regulations-persons-administering`
