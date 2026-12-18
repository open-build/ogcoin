# OGC issuance reconciliation — December 17, 2026

The extra 1.37 OGC is explained by an issuer-funded airdrop. All times below are UTC. The transaction proves issuance. The attribution to the airdrop script follows from matching the four destination addresses in order against tools/airdrop_recipients.txt and the issuer-funded randomized 1–3 OGC payments in tools/airdrop_distribution.py at commit 1a13a91.

| October 29, 2025 | Ledger | Result |
| --- | --- | --- |
| 14:22:50 | 59605460 | [Issuer issued 1,000,000,000 OGC](https://stellar.expert/explorer/public/tx/97968b703a8a29123d2d33d3c961674437cd9ac8b81d2d05c9bc0d8146240f4c) |
| 14:23:01 | 59605462 | [10,000 transferred from distribution to the future issuer co-signer](https://stellar.expert/explorer/public/tx/1416fb8b2c512e863dbe266a4e4d701d2ba3542bee779a5cc1211af1d3c9d0da) |
| 16:24:02 | 59606733 | [Issuer paid 1.37 directly to that same account](https://stellar.expert/explorer/public/tx/8175311c5bef6ef22d19fb5591c6a3747277cee15766744aa01b0215aac2fe6b) |
| 16:24:07–19 | 59606734–36 | 2.88, 2.64 and 2.50 failed with PAYMENT_NO_TRUST. No OGC issued. |

Evidence checked against Stellar public network history archive core_live_001. Decode transactions, ledger headers and results from the checkpoints ending 59605503 and 59606783. Match the transaction envelope hash using the public network passphrase to the result entry. Both issuer payments returned txSUCCESS and PAYMENT_SUCCESS.

On January 14 the recipient [placed 500 into a claimable balance](https://stellar.expert/explorer/public/tx/3f638db0a98245558bb6b4abfa5eb3d2f5b9cfc86bd2f07e445e84701e29fa0b), leaving 9,501.37. On June 23 distribution [sent 1 to liquidity](https://stellar.expert/explorer/public/tx/026b49b39760343d8f1d9f22745e0cf0a52bb8395ab871f72e4866b747168299), leaving 999,989,999. Neither movement changed total supply.

999,989,999 + 9,501.37 + 1 + 500 = 1,000,000,001.37 OGC. The July trustline-only figure excludes 500 claimable OGC. This reconciliation describes outstanding units, not a hard cap or market float.

For future rewards, retire direct issuer payments from the legacy airdrop process. Use existing inventory with independent approval and record each batch. No accounting correction requires moving funds.

## Correction confirmed at ledger 66052535

At 2026-12-18 00:33:35 UTC the original holder [returned 1.37 OGC to the issuer](https://horizon.stellar.org/transactions/31d377209504650e6734125d938595d03dce3e025011033f8eb73b82751e0137/operations). The holder retained 9,500 OGC. Distribution held 999,989,999 and liquidity held 1. Together these trustlines held 999,999,500 OGC. The existing 500 claimable OGC brought outstanding supply to exactly 1,000,000,000 OGC. This is a point-in-time total. The issuer can still issue more. Do not repeat the correction.
