# OpenGreenCoin Whitepaper Draft

Working draft: 2026-07-04

Status: draft for internal review. Do not publish as final until reviewed by Open.Build leadership and qualified legal/tax/compliance counsel.

## 1. Executive Summary

OpenGreenCoin, traded as OGC, is a Stellar Public Network asset sponsored and maintained by Open.Build, a nonprofit supporting open source projects and developer education. OGC is intended to support transparent open-source funding experiments, contributor rewards, sponsorship flows, and impact-oriented treasury activity.

OGC is experimental. It is not equity, debt, ownership, voting stock, legal tender, a fiat-backed asset, or a promise of redemption, profit, dividend, buyback, salary value, price support, or liquidity.

## 2. Project Purpose

OGC is designed to help Open.Build coordinate:

- open-source project sponsorships;
- public-good software grants;
- developer education and contributor programs;
- transparent impact treasury records;
- official routed payment flows with a disclosed 95/5 split.

The initial social-purpose policy routes 5 percent of official app, campaign, marketplace, and sponsorship payments to the Open Source Impact Treasury. Direct peer-to-peer transfers are not modified.

## 3. Sponsor And Maintainer

Sponsor and maintainer: Open Build, an Oregon 501(c)(3) nonprofit organization.

Open Build is the nonprofit parent and sole member of Buildly LLC, its wholly owned, for-profit operating subsidiary, effective January 28, 2026. Buildly is the first commercial OGC integration partner through CollabHub but does not custody user keys, operate an OGC exchange, or promise OGC liquidity or value. Gregory Lind is the current authorized representative and interim operational approver. Public contact: `team@open.build`; public location: State of Oregon, USA.

Formation, tax-exemption, and subsidiary facts should be verified through their authoritative public filing sources rather than duplicated in this repository. Privileged counsel advice and nonpublic governance material remain outside the public repository.

## 4. Asset Details

- Asset code: `OGC`
- Network: Stellar Public Network
- Issuer: `GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57`
- SEP-1 metadata: `https://www.opengreencoin.com/.well-known/stellar.toml`
- Public site: `https://www.opengreencoin.com/`
- Transparency log: `https://www.opengreencoin.com/transparency.html`
- Explorer: `https://stellar.expert/explorer/public/asset/OGC-GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57`

OGC is a Stellar classic issued asset. It is not a smart contract token.

## 5. Governance

Issuer governance:

- The issuer account is a cold governance account.
- Issuer signer policy is hardened with high threshold 2.
- The issuer is not locked; OGC should not make fixed-supply claims unless a separate issuer-lock or signed supply policy is approved and implemented.

Treasury governance:

- Treasury account: `GDMAMIC6SBYCF4NUQ6RBTUIFB5WWWS3TTDHXNCOUOLDFEPK5XOOU525F`
- Treasury policy: 2-of-3 for medium and high threshold actions.
- Treasury activation transaction: `e89ac511c4a0ad764d8e2703b372f556c204a873c35f29f9969f9d1e84f4c493`

## 6. Tokenomics

The ledger-derived supply snapshot updated 2026-07-31 is recorded in
`data/supply-reconciliation.json` and reproduced by `tools/supply_report.py`.

- Total OGC held by authorized trustlines: `999,999,501.3700000`.
- Distribution reserve: `999,989,999.0000000`.
- Issuer-signer account: `9,501.3700000`.
- Liquidity account: `1.0000000`.
- Treasury account: `0.0000000`.
- Grant account: `0.0000000`.
- Buildly marketplace account: `0.0000000`.
- Non-organizational holders in this snapshot: zero.

For this report, “outstanding supply” means OGC balances held outside the issuer
account. “Circulating supply” is not presented as a market-float figure because
all current balances are held by designated organizational accounts. The issuer
remains active, so this is a point-in-time ledger reconciliation, not a fixed or
maximum-supply claim.

Current public policy: no additional OGC should be issued without a public proposal, approval by project leadership, a waiting period of at least seven days, and a post-transaction ledger record.

## 7. Distribution And Utility

Expected OGC uses:

- opt-in airdrops and contributor rewards;
- reviewed open-source grants;
- official sponsorship and marketplace flows;
- transparent impact treasury contributions;
- community participation experiments.

All scaled distributions should be opt-in, trustline-based, validated before signing, and recorded publicly after execution.

## 8. Impact Treasury Policy

Official routed OGC payments may use a disclosed 95/5 split:

- 95 percent to the recipient;
- 5 percent to the Open Source Impact Treasury.

Excluded flows include direct peer-to-peer transfers, wallet-to-wallet transfers, DEX trades, liquidity activity, airdrops, grant disbursements, payroll, refunds, treasury disbursements, and issuer operations.

Treasury funds may support open-source projects aligned with climate resilience, community software, public-good infrastructure, education, ethical AI, and aligned open-source projects.

## 9. Market And Liquidity Policy

OGC currently has policy-limited discovery liquidity. Liquidity does not imply valuation, stability, redemption, buyback, or exchange-listing readiness.

Any increase in liquidity exposure should require:

- legal review;
- treasury approval;
- updated public policy;
- public wallet disclosure;
- reconciliation records;
- pause conditions.

## 10. Legal, Tax, Payroll, And Compliance Notes

This draft does not determine OGC's legal classification. Before exchange applications or payroll use, Open.Build should obtain counsel review covering:

- securities and commodities analysis;
- nonprofit fundraising and charitable solicitation;
- consumer protection and marketing claims;
- sanctions/AML screening for scaled distributions;
- payroll, tax, wage, withholding, and reporting issues;
- MiCA/EEA whitepaper obligations if European trading is pursued.

## 11. Risks

Material risks include:

- low adoption;
- low or unavailable liquidity;
- price volatility;
- custody loss;
- signer compromise;
- regulatory uncertainty;
- tax and payroll uncertainty;
- inability to list on exchanges;
- technical integration friction for Stellar classic assets;
- governance or policy mistakes.

## 12. Roadmap

Near-term:

- complete legal review;
- complete data room;
- grow trustlines through known testers;
- run initial public grant/sponsorship pilots;
- publish monthly impact reports.

Medium-term:

- update liquidity policy if exposure expands;
- improve Stellar ecosystem discoverability;
- prepare CoinGecko/CoinMarketCap materials;
- approach smaller or Stellar-aware venues if legally cleared.

Long-term:

- submit major-exchange applications only when legal, market, technical, and traction evidence are mature.

## 13. Appendix: Public References

- Public site: `https://www.opengreencoin.com/`
- SEP-1 metadata: `https://www.opengreencoin.com/.well-known/stellar.toml`
- Trust page: `https://www.opengreencoin.com/trust.html`
- Governance: `https://www.opengreencoin.com/governance.html`
- Impact policy: `https://www.opengreencoin.com/impact-policy.html`
- Liquidity policy: `https://www.opengreencoin.com/liquidity-policy.html`
- Transparency log: `https://www.opengreencoin.com/transparency.html`
