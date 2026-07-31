# OGCoin Exchange Application Draft

Last updated: 2026-07-04

Status: **draft only, not submitted**.

This worksheet prepares the Coinbase/Kraken application answers without submitting prematurely. Do not submit until Open.Build leadership and qualified counsel approve the legal, tokenomics, custody, and market-quality package.

## Official Filing Paths

- Coinbase Asset Listings Process: https://www.coinbase.com/exchange/asset-listings
- Coinbase listings / Asset Hub path: https://www.coinbase.com/listings
- Kraken get listed: https://www.kraken.com/get-listed
- Kraken listing request guidance: https://support.kraken.com/articles/360001388206-new-asset-listing-requests
- Kraken EEA/MiCA whitepaper guidance: https://support.kraken.com/articles/kraken-asset-listing-whitepapers

## Current Submission Decision

Do not submit yet.

Reasons:

- legal review is not complete;
- whitepaper is draft only;
- tokenomics and circulating supply memo are not complete;
- trustline adoption is low;
- market quality is not ready for a major centralized exchange;
- Gregory Lind is the authorized representative; counsel review and any application-specific approval record remain incomplete;
- Stellar classic asset support may require custom integration review.

## Project Summary

| Field | Draft Answer |
| --- | --- |
| Asset name | OpenGreenCoin / OGCoin |
| Asset symbol | OGC |
| Network | Stellar Public Network |
| Asset type | Stellar classic issued asset |
| Issuer | `GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57` |
| Public site | `https://www.opengreencoin.com/` |
| SEP-1 metadata | `https://www.opengreencoin.com/.well-known/stellar.toml` |
| Explorer | `https://stellar.expert/explorer/public/asset/OGC-GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57` |
| Sponsor / maintainer | Open Build, an Oregon 501(c)(3) nonprofit organization |
| Organization status | Open Build, an Oregon 501(c)(3); reviewers should verify directly through authoritative IRS and Oregon public registries |
| Project mission | Support open-source funding, developer education, and transparent public-good impact experiments |
| Whitepaper | Draft: `devdocs/OGC_WHITEPAPER_DRAFT.md` |
| Transparency log | `https://www.opengreencoin.com/transparency.html` |
| GitHub | `https://github.com/open-build/ogcoin` |

## Technical Specifications

| Field | Draft Answer |
| --- | --- |
| Blockchain | Stellar |
| Network passphrase | `Public Global Stellar Network ; September 2015` |
| Token standard | Stellar classic asset issued by account |
| Smart contract | Not applicable |
| Decimals | 7 |
| Trustline required | Yes |
| Issuer account | `GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57` |
| Distribution wallet | `GDD6IVZJVY3ZFWJ5T5BCZDURLF64ZTQJDDR5X5A7XEDJYTEC6ISDGWZB` |
| Treasury wallet | `GDMAMIC6SBYCF4NUQ6RBTUIFB5WWWS3TTDHXNCOUOLDFEPK5XOOU525F` |
| Grant wallet | `GAY2LYDC2YSAQ4VBQTG64LFZZHUB52UP3ACBTWLBWBDFBNH3ZCIWYFQV` |
| Liquidity wallet | `GAL3OOPQRNZ3MFX3AUR45M7P2DBF5LWSH3XWFI5CN7SZEMQWLOOOCRRC` |

## Governance And Custody

| Field | Draft Answer |
| --- | --- |
| Issuer signer policy | Hardened; medium/high issuer changes require two signer weights |
| Issuer hardening transaction | `f4deef4595aef811db59d173df37714b232886954b8dc885579b8a0095d12ca0` |
| Treasury signer policy | 2-of-3; treasury master, approval signer, recovery signer |
| Treasury multisig transaction | `e89ac511c4a0ad764d8e2703b372f556c204a873c35f29f9969f9d1e84f4c493` |
| Custody memo | Needed |
| Emergency recovery policy | Needed |
| Exchange application authority | Needed |

## Tokenomics

| Field | Draft Answer |
| --- | --- |
| Issued supply | Needs reconciled supply memo |
| Circulating supply | Needs methodology |
| Future issuance policy | Public proposal, leadership approval, waiting period, ledger record; counsel review needed |
| Fixed supply claim | Do not make fixed-supply claims while issuer authority remains active |
| Treasury allocation | Needs complete tokenomics memo |
| Grant allocation | Needs complete tokenomics memo |
| Liquidity allocation | Currently policy-limited test inventory only |
| Impact contribution | Official routed flows may use disclosed 95/5 split; direct peer-to-peer transfers excluded |

## Market And Traction

| Metric | Current |
| --- | ---: |
| Authorized trustlines | 5 |
| Funded holders | 3 |
| OGC trades | 0 |
| OGC/XLM bids | 0 |
| OGC/XLM asks | 1 |
| Liquidity pools | 0 |
| StellarExpert rating average | 1.7 |

Major exchange submission should wait until the 90-day traction sprint improves these numbers and legal review supports broader trading.

## Legal / Compliance

| Field | Status |
| --- | --- |
| Token classification memo | Needed |
| Nonprofit fundraising review | Needed |
| Payroll/tax memo | Needed |
| Sanctions/AML policy | Needed |
| Consumer risk disclosure review | Needed |
| Jurisdiction exclusions | Needed |
| MiCA/EEA whitepaper applicability | Needed |

## Coinbase-Specific Notes

Coinbase publicly states that assets are reviewed against legal, compliance, and technical security standards, followed by quantitative and qualitative business assessments and ongoing monitoring. Do not submit until the data room can answer those categories cleanly.

Open question: whether Coinbase will prioritize or support a Stellar classic issued asset without substantial custom integration.

## Kraken-Specific Notes

Kraken asks issuers to submit one application per token and not use support tickets or repeated community submissions. Kraken's get-listed flow expects mission, technical specifications, tokenomics, team, liquidity potential, market fit, security, and regulatory posture. EEA listing may require a MiCA-compliant whitepaper package.

## Minimum Before Submission

- direct authoritative registry verification of IRS status, Oregon entity status, and the filed Open Build–Buildly LLC relationship;
- authorized listing contact;
- leadership or board application approval;
- counsel-reviewed legal memo;
- counsel-reviewed whitepaper;
- tokenomics and supply reconciliation memo;
- custody and signer-control memo;
- market-quality plan;
- stronger adoption metrics from the 90-day sprint.
