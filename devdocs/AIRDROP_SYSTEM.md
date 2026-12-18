# OGC Airdrop + Open Source Funding Program

## 🎯 Overview

We've created a comprehensive airdrop pilot system that distributes small OGC test amounts, validates trustlines, and identifies open source projects for future review.

## 🌐 Website Integration

### New Pages Created:
- **`airdrop.html`** - Complete airdrop landing page with:
  - Trustline setup instructions
  - Project submission form
  - FAQ section
- Open source project review language

### Main Site Updates:
- Added prominent airdrop banner section
- Updated navigation with airdrop link
- Replaced project funding promises with policy-gated project review language

## 🛠️ Technical Components

### Backend Tools:
1. **`airdrop_handler.py`** - Processes submissions
   - Validates Stellar addresses
   - Checks account existence
   - Verifies OGC trustlines
   - Manages recipient lists
   - Tracks funding candidates

2. **`establish_trustlines.py`** - Trustline management
   - Instructions generation
   - Test account creation
   - Manual trustline setup

3. **`airdrop_distribution.py`** - Token distribution (existing, enhanced)

### Data Files Generated:
- `airdrop_submissions.jsonl` - All submission records
- `funding_candidate_projects.csv` - Projects for funding review
- `airdrop_recipients.txt` - Valid recipients list

## 🪂 How It Works

### For Users:
1. **Visit** `airdrop.html`
2. **Setup** OGC trustline in Stellar wallet
3. **Submit** project information
4. **Receive** a discretionary small OGC distribution if eligible

### For Administrators:
1. **Collect** submissions via `airdrop_handler.py`
2. **Review** projects in `funding_candidate_projects.csv`  
3. **Run** airdrops to validated recipients
4. **Review** projects for future grant consideration

## Pilot Distribution Structure

### What We Offer:
- **Immediate**: small discretionary OGC test distributions for eligible participants
- **Featured**: project review for possible future listing
- **Future grants**: subject to approved treasury, governance, and disclosure policy

### Selection Criteria:
- Active open source project
- Clear community value
- Cryptocurrency funding utility
- Development team engagement

## 🔧 Usage Examples

### Process Demo Submission:
```bash
python3 airdrop_handler.py demo
```

### Generate Reports:
```bash
python3 airdrop_handler.py report
```

### Prepare an unsigned distribution

Public enrollment and sending remain on hold. Use one reviewed opt-in public address per line in a private file outside the website. Never use the old demo list. Group recipients by fixed amount (1–3 OGC), up to 25 per batch. The offline preview checks the list only. The build checks mainnet inventory, exact hybrid signer policy and recipient trustlines. Review the XDR privately, sign with two independent wallets and submit once. Reconcile the result before preparing another batch. Record only the reviewed public summary. Neither script reads a seed or submits anything.

```bash
python3 airdrop_dry_run.py --recipients PRIVATE_LIST --amount 1
python3 airdrop_distribution.py --recipients PRIVATE_LIST --amount 1 --recovery RECOVERY_PUBLIC_KEY
```

### Check Account Trustlines:
```bash
python3 establish_trustlines.py
```

## 📊 Current Status

### ✅ Completed:
- Website integration with airdrop page
- Complete trustline setup system
- Automated submission processing
- Recipient validation and management
- Project funding candidate tracking
- Replaced historical issuer-funded airdrops with distribution-only unsigned transactions.

### Pending
1. Recheck the active 2-of-3 policy before every batch (activation ledger 66052389).
2. Complete launch review before inviting participants.
3. Verify each approved batch and reconcile inventory with the public log.

## 🌟 Impact

This system transforms a simple token airdrop into a **comprehensive open source funding discovery and support mechanism**, creating value for both token distribution and the broader developer community.

### Key Benefits:
- **For Recipients**: Free tokens + funding opportunities
- **For Projects**: Exposure + financial support
- **For OGC**: Community building + ecosystem growth
- **For Open Source**: New funding model demonstration

## 📝 Files Structure

```
tools/
├── airdrop_handler.py              # Submission processing
├── establish_trustlines.py         # Trustline management  
├── airdrop_distribution.py         # Token distribution
├── airdrop_recipients.txt          # Current recipients
├── airdrop_submissions.jsonl       # All submissions
├── funding_candidate_projects.csv  # Projects for review
└── trustline_instructions.txt      # User instructions

website/
├── airdrop.html                    # Main airdrop page
└── index.html                      # Updated with airdrop integration
```

Ready to launch! 🚀
