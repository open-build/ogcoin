# OGCoin Exchange Data Room Index

Last updated: 2026-07-30

This is the working checklist for a future exchange, market-maker, wallet, legal, or institutional review package. Keep secrets, seed phrases, private payroll data, and private donor/customer data out of this data room.

## 1. Organization

| Item | Status | Owner | Notes |
| --- | --- | --- | --- |
| Open Build legal name and jurisdiction | Confirmed | Gregory Lind | Open Build; Oregon 501(c)(3). Verify through the authoritative IRS and Oregon public registries. |
| Legal/org intake checklist | Updated | Gregory Lind | `devdocs/LEGAL_ORG_INTAKE_CHECKLIST.md` records the confirmed public-safe facts. |
| Nonprofit status evidence | Confirmed; public lookup | Gregory Lind + counsel | Retrieve directly through IRS Tax Exempt Organization Search; do not duplicate the public record in this repository. |
| Public business/contact address | Confirmed | Gregory Lind | State of Oregon, USA; `team@open.build`. |
| Board/leadership roster | Needed | Project lead | Include public bios and conflict policy where appropriate. |
| Authorized listing contact | Confirmed | Gregory Lind | Gregory Lind; `team@open.build`. Keep private phone details outside the public repository. |
| Board or leadership listing resolution | Needed | Counsel + leadership | Approves exchange applications and states who may communicate with exchanges. |

## 2. Asset Identity

| Item | Status | Evidence |
| --- | --- | --- |
| Asset code | Done | `OGC` |
| Network | Done | Stellar Public Network |
| Issuer account | Done | `GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57` |
| SEP-1 metadata | Done | `https://www.opengreencoin.com/.well-known/stellar.toml` |
| Asset explorer | Done | `https://stellar.expert/explorer/public/asset/OGC-GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57` |
| Public site | Done | `https://www.opengreencoin.com/` |
| Transparency log | Done | `https://www.opengreencoin.com/transparency.html` |
| Trust/risk page | Done | `https://www.opengreencoin.com/trust.html` |
| Governance policy | Done | `https://www.opengreencoin.com/governance.html` |

## 3. Tokenomics And Supply

| Item | Status | Notes |
| --- | --- | --- |
| Total issued supply memo | Done | `data/supply-reconciliation.json`; reproduce with `python3 tools/supply_report.py`. |
| Circulating supply methodology | Done | No market-float claim while all current trustline balances are held in designated organizational accounts. |
| Issuance authority policy | Partial | Issuer is multisig-hardened, but not locked. Do not claim fixed supply unless separately approved and implemented. |
| Distribution schedule | Needed | Include airdrops, grants, sponsorships, treasury, liquidity, and reserve treatment. |
| Treasury cap policy | Partial | Current pilot caps exist. Any increase needs public approval. |
| Impact contribution policy | Done | `impact-policy.html` and `data/impact-policy.json`. |

## 4. Governance And Custody

| Item | Status | Evidence |
| --- | --- | --- |
| Issuer signer policy | Done | Tx `f4deef4595aef811db59d173df37714b232886954b8dc885579b8a0095d12ca0`; low 1, medium 2, high 2. |
| Treasury signer policy | Done | Tx `e89ac511c4a0ad764d8e2703b372f556c204a873c35f29f9969f9d1e84f4c493`; 2-of-3 for medium/high actions. |
| Signer custody memo | Needed | Public-safe description of backup, recovery, and access control. Do not include seeds. |
| Emergency recovery policy | Needed | Include key rotation, compromised signer response, and incident reporting. |
| Treasury approval workflow | Interim | Gregory Lind is the current approver; published multisig and policy limits remain mandatory. |

## 5. Legal And Compliance

| Item | Status | Notes |
| --- | --- | --- |
| Token classification memo | Needed | Securities, commodities, payments, charitable fundraising, utility, and jurisdictional analysis. |
| Legal review brief | Drafted | `devdocs/LEGAL_REVIEW_BRIEF.md` is ready for counsel intake. |
| Nonprofit fundraising review | Needed | Confirm whether OGC donations, sponsorships, and impact contributions have charitable-solicitation implications. |
| Payroll/tax memo | Needed | Required before employee compensation use. Readiness workflow drafted in `devdocs/PAYROLL_PILOT_READINESS.md`. |
| Sanctions/AML policy | Needed | Required before scaled distributions or exchange outreach. |
| Consumer risk disclosures | Partial | Public trust page exists; counsel should review. |
| MiCA/EEA whitepaper applicability | Needed | Required if pursuing EEA trading or venues requiring MiCA materials. |

## 6. Security And Technical

| Item | Status | Notes |
| --- | --- | --- |
| Technical asset description | Done | Whitepaper and public metadata describe the Stellar classic asset, issuer, trustlines, and policy boundaries. |
| Smart contract audit | Not applicable | OGC is a Stellar classic issued asset, not a smart contract token. Explain this clearly. |
| Website/source audit | Needed | Static site, GitHub Pages, ForgeWeb workflow, CI checks. |
| Wallet integration notes | Done | `trustline.html` documents supported onboarding paths. |
| Incident history | Needed | Include signer/lobstr recovery lessons without exposing private data. |

## 7. Market And Traction

| Item | Current | Target Before Major CEX |
| --- | --- | --- |
| Authorized trustlines | 5 | 100-500+ real opt-in users |
| Funded holders | 3 | 25-100+ |
| OGC trades | 0 | Consistent organic activity |
| Liquidity pools | 0 | Policy-approved liquidity if legally cleared |
| Bids | 0 | Documented bid-side support if legally cleared |
| Public grant records | 0 funded OGC grant records | 5+ reviewed grant/sponsorship records |
| Impact checkout usage | Pilot available | Real, reconciled transactions |

## 8. Exchange Application Materials

| Item | Status |
| --- | --- |
| One-page project summary | Needed |
| Exchange application draft | Drafted |
| Whitepaper | Draft needed |
| Tokenomics spreadsheet | Needed |
| Legal memo summary | Needed |
| Market/liquidity plan | Needed |
| Team/org bios | Needed |
| Technical integration notes | Needed |
| Public risk factors | Partial |
| Roadmap | Partial |
| Community/traction metrics | Needed |
| Press/media kit | Needed |

## 9. Campaign Trackers

| Item | Status | Notes |
| --- | --- | --- |
| Trustline campaign process | Drafted | `devdocs/TRUSTLINE_CAMPAIGN_TRACKER.md` defines the first 25-tester campaign. |
| Private trustline tracker template | Drafted | `devdocs/TRUSTLINE_CAMPAIGN_TRACKER_TEMPLATE.csv`; copy into `.ogcoin-campaigns/` before use. |
| Trustline tracker checker | Drafted | `tools/trustline_campaign_status.py` checks private CSV rows without writing data. |
| Trustline outreach copy | Drafted | `devdocs/TRUSTLINE_OUTREACH_MESSAGES.md` includes public-safe messages for known contributors, employees/contractors, maintainers, and follow-ups. |
| Payroll pilot readiness workflow | Drafted | `devdocs/PAYROLL_PILOT_READINESS.md`, `devdocs/PAYROLL_PILOT_RECIPIENT_TEMPLATE.csv`, and `tools/payroll_pilot_check.py` support review-only recipient readiness checks. |
| CollabHub marketplace payment workflow | Drafted | `devdocs/COLLABHUB_MARKETPLACE_PAYMENTS.md`, `devdocs/COLLABHUB_PAYMENT_REQUEST_TEMPLATE.csv`, and `tools/collabhub_payment_links.py` generate non-custodial checkout links for approved marketplace payments. |

## Do Not Submit Yet

Do not submit Coinbase or Kraken applications until the legal package, whitepaper, traction metrics, and exchange-contact authority are ready. A thin or inconsistent application can make future conversations harder.
