# Distribution custody and outreach hold

Do not start advertising, solicit trades, pay promoters or automate social posts. The live dashboard and alerts are evidence for review, not release approval.

## Distribution change

- Verify the master wallet can sign. Use the existing treasury approval key GAPBRE2R7EQXWA5DXTI2DNPFFL24DXJ7UQ5AL453CV7M3E2V2B64E473 and a new distribution-only recovery key. Keep the three signers on independent devices with verified recoverable backups. Compare public addresses out of band and prove control before adding them. Keep all other signer roles separate. Never send recovery phrases.
- On December 17 the testnet policy transaction 5e8e4c0e005151ade7031ce6c50124e6d56246e49211203efe9cbee47be9ff24 rejected individual payment attempts from each key. Every pair succeeded. Repeat with python3 tools/distribution_policy.py --rehearse using disposable test funds.
- Run python3 tools/distribution_policy.py to inspect current authority and reserve. After confirming backups use --backed-up-public-keys APPROVAL_G_ADDRESS RECOVERY_G_ADDRESS. This produces a ten-minute unsigned envelope. Independently decode in a trusted wallet. Confirm mainnet, the distribution address, exactly two signer additions at weight one and one operation retaining master weight one and setting all thresholds to two. No payments. Stop on any discrepancy.
- Current master signs and submits once. Check the ledger before any retry. Run the same command again for exact verification. Record the hash and signer policy in governance and the public log. Update Assistant’s reviewed baseline only after confirmation. Future distributions and key changes require two signatures. Loss of two keys can immobilize the wallet.
- Reconcile the 500 OGC claimable balance and the 1 OGC offer against approvals. The historic supply file counts trustlines only. Do not treat that number as total supply. The extra 1.37 OGC is reconciled in devdocs/OGC_ISSUANCE_RECONCILIATION.md. Verify the pending correction against the original account and ledger before updating the baseline.

## Before any outreach

Require independent custody review, verified fulfillment and both refund legs, reconciled supply, published conflict and insider rules, no unresolved surveillance alerts, and jurisdiction-specific review of rewards and public wording. Record an explicit launch decision. Stop on unusual trades, impersonation, failed delivery or unauthorized account changes.

## First unpaid experiment after approval

1. Start with one opt-in demonstration for existing CollabHub users. Show a verified purchase and a refund. Invite five testers to report friction without token incentives.
2. Share a testnet walkthrough in the Open Build repository and a permitted Stellar developer showcase. Explain the contract, risks and test-only status. No price discussion or trading links.
3. If delivery succeeds, offer a listening session through NullRecords' own channels with a WAV sample and artist credits. Seek moderator permission before community posts. Disclose affiliations.
4. Review after seven days. Count unique successful deliveries, repeat buyers, support requests, refunds and complaints. Pause on any unresolved incident. Expand only after human review. No referral rewards, unsolicited DMs or coordinated buying.
