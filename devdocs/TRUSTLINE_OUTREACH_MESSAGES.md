# OGCoin Trustline Outreach Messages

Last updated: 2026-07-06

Purpose: grow real, opt-in OGC trustlines without making investment, exchange-listing, salary, redemption, or grant promises.

Current target: move from 5 authorized trustlines to 25 known testers, then reassess.

## Rules

- Ask for public Stellar `G...` addresses only.
- Never ask for secret keys, recovery phrases, QR codes containing secrets, or wallet screenshots with sensitive details.
- Do not promise profit, exchange listings, liquidity, payroll, grants, redemption, or future value.
- Keep contact details and private notes in `.ogcoin-campaigns/`, not the public repo.
- Publish aggregate progress only unless a person or project explicitly consents to public attribution.

## Known Contributor Message

```text
Open.Build is testing OGCoin, an experimental Stellar asset for open-source funding and developer education.

We are looking for a small group of known testers to add an opt-in OGC trustline so we can validate onboarding and distribution tooling.

Guide: https://www.opengreencoin.com/trustline.html

If you want to help, send only your public Stellar G... address after adding the trustline. Do not send any secret key, recovery phrase, or private wallet backup.

OGC is not an investment promise, equity, salary substitute, redemption right, grant guarantee, or exchange-listing promise.
```

## Overseas Employee Or Contractor Message

Use this only as an opt-in test invitation. Do not tie it to required wages or invoices.

```text
Open.Build is testing OGCoin as an optional open-source ecosystem reward. This does not replace your regular pay, invoice, or contract terms.

If you want to participate in the wallet test, add an OGC trustline using:
https://www.opengreencoin.com/trustline.html

Then send only your public Stellar G... address. Do not send secret keys or recovery phrases.

Any future OGC award would be optional, separately reviewed, and subject to tax, payroll, sanctions, and local-law checks.
```

## Open Source Maintainer Message

```text
Open.Build sponsors OGCoin, an experimental Stellar asset for open-source funding and developer education.

We are building a small opt-in tester group before any larger grant or distribution activity. If you maintain an open-source project and want to help test the wallet flow, add the OGC trustline here:
https://www.opengreencoin.com/trustline.html

After setup, send only your public Stellar G... address. Please do not send secret keys or wallet recovery material.

This is a test of onboarding and public-good distribution tooling. It is not a promise of funding, profit, exchange listing, redemption, or employment compensation.
```

## Follow-Up Message

```text
Quick follow-up on the OGC trustline test. If you want to participate, the setup guide is here:
https://www.opengreencoin.com/trustline.html

The only thing to send back is your public Stellar G... address after the trustline is active. No secret keys, no recovery phrases.

If you would rather not participate, no action is needed.
```

## Private Tracker Commands

```bash
cd /Users/greglind/Projects/Buildly/open-build/ogcoin
mkdir -p .ogcoin-campaigns
cp devdocs/TRUSTLINE_CAMPAIGN_TRACKER_TEMPLATE.csv .ogcoin-campaigns/trustline_campaign_2026-07.csv
python3 tools/trustline_campaign_status.py .ogcoin-campaigns/trustline_campaign_2026-07.csv
```

## Weekly Trustline Workflow

1. Invite 5 to 10 known people.
2. Add only opted-in public addresses to the private tracker.
3. Run the checker every Friday.
4. Send one follow-up after 5 to 7 days.
5. Stop contacting anyone marked `declined` or `do_not_contact`.
6. Update public metrics only after counts change.
