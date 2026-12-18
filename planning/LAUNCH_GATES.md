# Distribution custody and outreach hold

Do not start advertising, solicit trades, pay promoters or automate social posts. The live dashboard and alerts are evidence for review, not release approval.

## Distribution change

- Active on Stellar at ledger 66052389, transaction 636f90b6fc23b5ab5f84c36873c9ac7223fc02b59a06554a4dab3f328229b580. The distribution master, treasury approval signer and grant key each have weight one. Low, medium and high thresholds are two. Never change the other wallets to mirror this configuration without separate review.
- Verify with python3 tools/distribution_policy.py --backed-up-public-keys GAPBRE2R7EQXWA5DXTI2DNPFFL24DXJ7UQ5AL453CV7M3E2V2B64E473 GAY2LYDC2YSAQ4VBQTG64LFZZHUB52UP3ACBTWLBWBDFBNH3ZCIWYFQV. Expect verified status. Do not sign another setup transaction.
- Use separate custody for each key. Test recovery after changes and compare each signed request with its approval record. Loss of any two keys can immobilize the wallet.
- Reconcile the 500 OGC claimable balance and the 1 OGC offer against approvals. The historic supply file counts trustlines only. Do not treat that number as total supply. The extra 1.37 OGC is reconciled in devdocs/OGC_ISSUANCE_RECONCILIATION.md. The 1.37 OGC burn was verified in ledger 66052535. The resulting supply baseline is 1,000,000,000 OGC.

## Before any outreach

Require independent custody review, verified fulfillment and both refund legs, reconciled supply, published conflict and insider rules, no unresolved surveillance alerts, and jurisdiction-specific review of rewards and public wording. Record an explicit launch decision. Stop on unusual trades, impersonation, failed delivery or unauthorized account changes.

## First unpaid experiment after approval

1. Start with one opt-in demonstration for existing CollabHub users. Show a verified purchase and a refund. Invite five testers to report friction without token incentives.
2. Share a testnet walkthrough in the Open Build repository and a permitted Stellar developer showcase. Explain the contract, risks and test-only status. No price discussion or trading links.
3. If delivery succeeds, offer a listening session through NullRecords' own channels with a WAV sample and artist credits. Seek moderator permission before community posts. Disclose affiliations.
4. Review after seven days. Count unique successful deliveries, repeat buyers, support requests, refunds and complaints. Pause on any unresolved incident. Expand only after human review. No referral rewards, unsolicited DMs or coordinated buying.
