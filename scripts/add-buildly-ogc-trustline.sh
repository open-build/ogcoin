#!/usr/bin/env bash
# Reusable guarded OGC trustline flow for the Buildly marketplace wallet.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
TRUSTLINE_TOOL="${PROJECT_ROOT}/tools/create_ogc_trustline.py"

DEFAULT_ACCOUNT="GCJ6SWTI46G2BEJ3LQ72WBPTEQJ3PI2AMUCC4DUSGVOLSQXC3TW6EY6A"
DEFAULT_LIMIT="1000"

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  echo "Usage: scripts/add-buildly-ogc-trustline.sh [ACCOUNT_G_ADDRESS] [OGC_LIMIT]"
  echo "Defaults: Buildly marketplace wallet and a 1000 OGC limit."
  exit 0
fi

if [[ ! -f "${TRUSTLINE_TOOL}" ]]; then
  echo "ERROR: trustline tool not found: ${TRUSTLINE_TOOL}" >&2
  exit 2
fi
if [[ ! -t 0 ]]; then
  echo "ERROR: an interactive terminal is required for the hidden seed prompt" >&2
  exit 2
fi

account="${1:-${DEFAULT_ACCOUNT}}"
limit="${2:-${DEFAULT_LIMIT}}"

cleanup() { unset OGC_TRUSTLINE_SECRET; }
trap cleanup EXIT INT TERM

printf 'Buildly wallet secret (input hidden): '
IFS= read -r -s OGC_TRUSTLINE_SECRET
printf '\n'
export OGC_TRUSTLINE_SECRET

echo
echo "Reviewing the Stellar Mainnet trustline without submitting..."
python3 "${TRUSTLINE_TOOL}" --account "${account}" --limit "${limit}"

echo
printf 'Type TRUST OGC to sign and submit this Mainnet transaction: '
IFS= read -r confirmation
if [[ "${confirmation}" != "TRUST OGC" ]]; then
  echo "Cancelled. No transaction was submitted."
  exit 1
fi

python3 "${TRUSTLINE_TOOL}" --account "${account}" --limit "${limit}" --submit

echo
echo "OGC trustline submitted. The wallet seed has been cleared from this process."
