# OGC merchant pilot — 90 days from kickoff

Targets only. Keep exchange applications and liquidity funding off the critical path.

## Days 1–15 — Verify one Publisher order

The approved CollabHub rehearsal costs 10 OGC. Check 9.5 OGC to Publisher and 0.5 to the treasury, reject a duplicate claim and rehearse both refund legs. Settlement is still unconfirmed.

## Days 16–30 — Open a small NullRecords catalog

Test one ebook, one lossless album and one audiobook. Show the split before signing. Verify delivery and offer a separate donation with no download. Prices and recipient approval are pending.

## Days 31–45 — Test optional rewards

Invite 25 participants to earn and spend OGC. Record the cost of rewards and how many people use them again.

## Days 46–60 — Test international invoices

Keep invoices in local currency. Evaluate bank transfers and optional USDC in two countries after checking provider coverage, fees and local requirements. Keep wages in ordinary payroll. Any extra OGC award needs separate review and consent.

## Days 61–75 — Invite three independent sellers

Give each seller a fixed OGC catalog, a verified receipt and a refund process. Confirm that sellers can spend what they receive.

## Days 76–90 — Review repeat purchases

Aim for 100 verified purchases and 20 repeat buyers. Publish aggregate results, refunds and treasury receipts. Review liquidity only after measuring demand. An exchange listing is optional.

---

## Historical planning reference (superseded)

# OGC Legitimization and Circulation — 90-Day Working Plan

Planning window: August 3–October 30, 2026
Status: archived; re-baselined 2026-08-14; dates are targets, not public commitments

## Desired outcome

Establish OGC as a documented, auditable, opt-in Stellar asset with a legally reviewed relationship between Open Build and Buildly, a reconciled supply policy, and evidence of limited real use through CollabHub, contributor awards, and open-source microgrants.

## Operating model to approve

- Open Build owns OGC's mission, governance, public-benefit policy, and impact reporting.
- Buildly is the first commercial integration and circulation partner.
- Buildly does not custody user keys, promise liquidity or value, or operate an exchange.
- Selected official Buildly marketplace payments may use the disclosed atomic 95/5 route.
- Direct transfers, payroll, grants, refunds, issuer operations, and liquidity activity do not use the 95/5 route.

## Workstreams

### 1. Entity, legal, and governance

Deliverables:

- Open Build–Buildly relationship record.
- OGC governance resolution.
- Related-party and conflict-of-interest policy.
- Focused counsel brief and written issue disposition.
- Approved public wording for acquisition or management claims.

Exit gate: leadership and counsel agree on the legal entities, issuer control, treasury beneficiary, Buildly role, and permitted pilot activities.

### 2. Supply, custody, and transparency

Deliverables:

- Ledger-derived supply reconciliation.
- Organizational wallet inventory and role map.
- Supply and future-issuance policy.
- Signer/custody register without private keys.
- Governance and Supply Package v1.0.
- Updated SEP-1 metadata and monthly reporting template.

Exit gate: every public supply and account claim can be reproduced from the ledger or an approved organizational record.

### 3. Public documentation

Deliverables:

- Corrected OGC website claims.
- Updated whitepaper.
- Terms, privacy, risk, eligibility/sanctions, grants, conflicts, and complaints pages.
- Coordinated Open Build, Buildly, OGC, and SEP-1 descriptions.

Exit gate: no unsupported community-governance, allocation, environmental, acquisition, nonprofit, liquidity, price, redemption, or grant claims remain.

### 4. CollabHub marketplace pilot

Deliverables:

- Seller/listing opt-in and OGC recipient address.
- Trustline verification.
- Quote timestamp and USD reference-value record.
- Server-side transaction verification.
- Exact operation, amount, asset, recipient, treasury, memo, and success validation.
- Duplicate/replay prevention.
- Refund and exception workflow.
- Five to ten known pilot sellers or projects.

Exit gate: a known-party low-value order can be paid, verified, reconciled, and refunded without Buildly holding a secret key.

### 5. Contributor and microgrant pilots

Deliverables:

- Objective contributor-award criteria.
- Recipient opt-in, tax notice, trustline, and approval records.
- Public microgrant criteria and conflict declarations.
- Three-project grant cohort with milestone terms.
- Public-safe transaction and outcome reporting.

Exit gate: each distribution has an eligibility basis, approver, accounting value, transaction hash, and privacy-safe public record.

### 6. Measurement and liquidity decision

Track:

- Authorized trustlines and non-organizational holders.
- Monthly active payers and recipients.
- Completed and repeat marketplace payments.
- Contributor awards and microgrants.
- OGC distributed, retained, and routed to treasury.
- Wallet concentration.
- Order-book spread, depth, and actual trades.
- Payment, refund, compliance, and support exceptions.

90-day target:

- 25–50 verified trustlines.
- 10 completed marketplace payments.
- 10–20 contributor awards.
- Three microgrants.
- Ten repeat users.
- One complete public circulation and treasury report.
- Zero Buildly-custodied user keys.
- Zero unresolved material compliance or payment incidents.

Liquidity remains a decision gate, not a required outcome.

## Weekly decision cadence

Every Friday:

1. Review completed evidence, not reported activity alone.
2. Record decisions and owners.
3. Review legal, custody, payment, privacy, and reputation risks.
4. Compare circulation metrics with targets.
5. Approve the following week's externally visible actions.

## Immediate first-week checklist

- Record Gregory Lind as the interim executive sponsor, program lead, legal coordination owner, technical owner, treasury approver, grant approver, incident owner, and authorized representative.
- Use authoritative IRS, Oregon, and applicable LLC public filing sources to verify organizational facts without copying the source records into this repository.
- Review the ledger reconciliation in `data/supply-reconciliation.json`; regenerate with `python3 tools/supply_report.py` before publication cycles.
- Freeze unsupported website-copy changes until the coordinated disclosure update.
- Select one CollabHub listing for an internal-only payment rehearsal.
- Create the project in Buildly Labs and import or enter the backlog from `planning/ogc-labs-backlog.csv`.

## Re-baseline note — 2026-08-14

Completed or substantially implemented:

- Issuer signer hardening, treasury 2-of-3 multisig, public wallet roles, governance, impact, liquidity, trust, trustline, and transparency policies.
- Open Build–Buildly operating relationship record confirmed; organizational facts rely on authoritative public registry verification rather than duplicated source documents.
- Ledger-derived supply and organizational-wallet reconciliation.
- Removal of unsupported homepage allocation and universal-contribution claims.
- CollabHub OGC listing opt-in, trustline checks, non-custodial checkout, durable payment records, exact on-chain 95/5 verification, and transaction-hash replay protection.
- Publisher production configuration: dedicated Buildly marketplace wallet, Mainnet activation, OGC trustline, fixed `10 OGC` price, and client amount-override protection.

Still requires human or pilot evidence:

- Leadership confirmation of corporate facts and private approval/counsel record locations.
- Qualified legal/tax conclusions; no such conclusion is invented by repository documentation.
- Final whitepaper approval.
- A real known-party CollabHub settlement and refund rehearsal.
- Participant onboarding, contributor awards, microgrants, and recurring circulation reports.

## Revised milestone sequence

The program is approximately four to seven weeks ahead on technical and public-record infrastructure. The remaining schedule now emphasizes approval, controlled use, and evidence collection rather than additional foundational implementation.

| Milestone | Revised target | Position |
| --- | --- | --- |
| Open Build–Buildly relationship record | Completed 2026-07-30 | Complete |
| Supply and organizational-wallet reconciliation | Completed 2026-07-31 | Complete |
| CollabHub production implementation | Completed 2026-07-31 | Complete except live settlement/refund evidence |
| Governance resolution draft approval | 2026-08-14 | Keep approval gate |
| Focused counsel brief | 2026-08-21 | Keep legal gate |
| First known-party CollabHub payment | 2026-08-21 | Pulled forward from 2026-10-02 |
| Initial pilot participant onboarding | 2026-08-28 | Pulled forward from 2026-09-25 |
| Governance and Supply Package v1.0 | 2026-09-04 | Keep approval gate |
| Coordinated public disclosures | 2026-09-11 | Publish only after applicable counsel disposition |
| First microgrant cohort | 2026-09-18 | Pulled forward from 2026-10-09 |
| First circulation and treasury report | 2026-09-30 | Pulled forward from 2026-10-16 |
| Liquidity decision gate | 2026-10-23 | Unchanged; requires usage and legal evidence |
| 90-day review | 2026-10-30 | Unchanged |
