#!/usr/bin/env bash
# Create and pay one live CollabHub Publisher pilot order from the CLI.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
PAYER="${1:-GBZAC66WWHFU2FEOG5KECSEVR6EJO7BYK63UGB52SENDN4JEJTJEVK5L}"
RECIPIENT="GCJ6SWTI46G2BEJ3LQ72WBPTEQJ3PI2AMUCC4DUSGVOLSQXC3TW6EY6A"
ISSUER="GDSIFZE6L35WW2VMI2GDEA44HO34QNAAXTC473ZQDQZEUM2HGCC6GY57"
ORDER_URL="https://collab.buildly.io/marketplace/app/publisher/ogc-checkout/"

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  echo "Usage: scripts/pay-publisher-pilot.sh [PAYER_G_ADDRESS]"
  echo "Creates a live 10 OGC Publisher order, reviews it, then submits only after exact confirmation."
  exit 0
fi
if [[ ! -t 0 ]]; then
  echo "ERROR: an interactive terminal is required" >&2
  exit 2
fi

headers="$(mktemp)"
cleanup() {
  unset OGC_PAYER_SECRET
  rm -f "${headers}"
}
trap cleanup EXIT INT TERM

curl -fsS -D "${headers}" -o /dev/null "${ORDER_URL}"
checkout_url="$(awk 'BEGIN{IGNORECASE=1} /^location:/ {sub(/^[^:]*:[[:space:]]*/, ""); sub(/\r$/, ""); print; exit}' "${headers}")"
if [[ -z "${checkout_url}" ]]; then
  echo "ERROR: CollabHub did not return a checkout redirect" >&2
  exit 2
fi

parsed="$(python3 - "${checkout_url}" <<'PY'
import sys
from urllib.parse import parse_qs, urlparse
q = parse_qs(urlparse(sys.argv[1]).query)
for key in ("recipient", "amount", "asset", "issuer", "flow", "reference", "app"):
    print(q.get(key, [""])[0])
PY
)"
values=()
while IFS= read -r line; do values+=("${line}"); done <<< "${parsed}"
recipient="${values[0]:-}"
amount="${values[1]:-}"
asset="${values[2]:-}"
issuer="${values[3]:-}"
flow="${values[4]:-}"
reference="${values[5]:-}"
app="${values[6]:-}"

[[ "${recipient}" == "${RECIPIENT}" ]] || { echo "ERROR: unexpected recipient" >&2; exit 2; }
[[ "${amount}" == "10.0000000" ]] || { echo "ERROR: unexpected gross amount" >&2; exit 2; }
[[ "${asset}" == "OGC" && "${issuer}" == "${ISSUER}" ]] || { echo "ERROR: unexpected asset" >&2; exit 2; }
[[ "${flow}" == "official_marketplace" && "${app}" == "publisher" ]] || { echo "ERROR: unexpected checkout flow" >&2; exit 2; }
[[ "${reference}" == CH-* ]] || { echo "ERROR: unexpected order reference" >&2; exit 2; }

output_dir="${PROJECT_ROOT}/.ogcoin-xdr/${reference}"
python3 "${PROJECT_ROOT}/tools/create_impact_payment_xdr.py" \
  --source "${PAYER}" --recipient "${RECIPIENT}" --gross-amount 10 \
  --flow-type official_marketplace --reference "${reference}" --output-dir "${output_dir}"
xdr_path="$(find "${output_dir}" -maxdepth 1 -type f -name '*.xdr' -print -quit)"

printf '\nPayer wallet secret (input hidden): '
IFS= read -r -s OGC_PAYER_SECRET
printf '\n'
export OGC_PAYER_SECRET

python3 "${PROJECT_ROOT}/tools/submit_stellar_xdr.py" --xdr "${xdr_path}" --expected-source "${PAYER}"
echo
echo "This submits exactly 9.5 OGC to Buildly and 0.5 OGC to the Impact Treasury."
printf 'Type PAY 10 OGC to sign and submit: '
IFS= read -r confirmation
if [[ "${confirmation}" != "PAY 10 OGC" ]]; then
  echo "Cancelled. The CollabHub order remains unpaid."
  exit 1
fi

python3 "${PROJECT_ROOT}/tools/submit_stellar_xdr.py" \
  --xdr "${xdr_path}" --expected-source "${PAYER}" --submit
echo "Order reference: ${reference}"
echo "Keep the transaction hash above for CollabHub verification."
