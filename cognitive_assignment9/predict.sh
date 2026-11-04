#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="${SCRIPT_DIR}/.env"
IMAGE_PATH="${1:-${HOME}/Desktop/medicine-test.jpg}"
ENDPOINT_ID="f69df677-051b-441e-b266-e92c15974880"

if [[ ! -f "${ENV_FILE}" ]]; then
  printf 'Missing %s\n' "${ENV_FILE}" >&2
  exit 1
fi

# shellcheck disable=SC1091
source "${ENV_FILE}"

if [[ -z "${LANDING_API_KEY:-}" ]]; then
  printf 'Set LANDING_API_KEY in %s before running this script.\n' "${ENV_FILE}" >&2
  exit 1
fi

if [[ ! -f "${IMAGE_PATH}" ]]; then
  printf 'Image file not found: %s\n' "${IMAGE_PATH}" >&2
  exit 1
fi

curl --fail-with-body --location --request POST \
  "https://predict.app.landing.ai/inference/v1/predict?endpoint_id=${ENDPOINT_ID}" \
  --header "apikey: ${LANDING_API_KEY}" \
  --form "file=@${IMAGE_PATH}"
