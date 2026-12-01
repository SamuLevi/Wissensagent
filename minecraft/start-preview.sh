#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then python3 -m venv .venv; fi
source .venv/bin/activate
pip install -r requirements-preview.txt
export MODEL_MODE=local STORE_MODE=sqlite ALLOW_EXTERNAL_DATA=false SRW_BRIDGE_URL=
export STATE_DIR="${STATE_DIR:-../.runtime/preview}"
if [ "${1:-}" = "--sample" ]; then
  export DATA_ROOT="$PWD/sample"
  company=demo
  export INGEST_PREFIX=
else
  export DATA_ROOT="$PWD/../data/companies"
  company="${1:-c_luetkemeier_brandes}"
  export INGEST_PREFIX="${INGEST_PREFIX:-share/Docuvault/Unternehmen}"
fi
python -m house.worker --enqueue "$company" --mode incremental --limit 30 --once
python -m house.worker &
worker=$!
trap 'kill "$worker" 2>/dev/null || true' EXIT
echo "Portal: http://127.0.0.1:8080 (lexikalische Vorschau, keine echten Graph/LLM-Abfragen)"
uvicorn house.api:app --host 127.0.0.1 --port 8080
