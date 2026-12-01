#!/usr/bin/env bash
# Run from a terminal on Mac/Linux. No SRW or rented server required.
set -euo pipefail
cd "$(dirname "$0")"
company=c_luetkemeier_brandes
if [ "$#" -gt 0 ]; then company="$1"; fi
command -v python3 >/dev/null || { echo "Bitte Python 3.11 oder 3.12 installieren."; exit 1; }
python3 -c 'import sys; assert sys.version_info[:2] in [(3,11),(3,12)], "Python 3.11 oder 3.12 verwenden"'
command -v docker >/dev/null || { echo "Bitte Docker Desktop installieren und öffnen."; exit 1; }
docker info >/dev/null 2>&1 || { echo "Docker Desktop starten und erneut versuchen."; exit 1; }
docker compose version >/dev/null
test -d "../data/companies/$company" || { echo "Unternehmensdaten fehlen. Git sparse-checkout erweitern."; exit 1; }
if [ ! -x .venv/bin/python ]; then python3 -m venv .venv; fi
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m house.setup_local
docker compose up -d
python -m house.check_services
echo "Du kannst jetzt bis zu 20 weitere Dokumente mit KI verarbeiten."
read -r -p "Stichprobe starten? Tippe JA (sonst nur Dashboard): " choice
if [ "$choice" = JA ]; then
  python -m house.worker --enqueue "$company" --mode incremental --limit 20 --prefix share/Docuvault/Unternehmen --queue-only
fi
python -m house.worker &
worker=$!
trap 'kill "$worker" 2>/dev/null || true' EXIT
echo "Öffne http://127.0.0.1:8080 – unter Pipeline siehst du die laufende Verarbeitung."
echo "Stoppen mit Ctrl+C. Datenbanken bleiben erhalten (docker compose stop zum Anhalten)."
uvicorn house.api:app --host 127.0.0.1 --port 8080
