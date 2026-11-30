# Daten und Zugänge — Fallstudie 16

## Incident-Pakete
`companies/b_wartio/ops/incidents/<INC-ID>/` je Incident:
- `logs.loki.jsonl` — Loki-Export (eine JSON-Zeile je Logeintrag; `labels` + `line`). Überwiegend Rauschen.
- `metrics.csv` — per-Minute-Metriken rund um das Fenster (`metrics_README.md` erklärt die Spalten).
- `alerts.json` — gefeuerte Prometheus-Alerts mit Zeiten.
- `deploy_log.jsonl` — Deployments/Config-Änderungen rund um das Fenster.
- `oncall_chat.md` — der On-Call-Chatverlauf (unordentlich, mit Fehlhypothesen).
- `status_page.md` — der öffentliche Statusseiten-Eintrag.
- `NOTES.md` — nennt das betroffene Repo und, falls bekannt, den relevanten git-Bereich (nur *wo*, nicht *was*).

Welche Incidents vorliegen, zeigt das Verzeichnis. Ein historischer Sev-1 (INC-2025-03) ist **nicht** als Paket
enthalten, sondern als Post-Mortem im Handbuch — er ist das Muster, nicht die Aufgabe.

## Code
`companies/b_wartio/code/wartio-platform.bundle` und `companies/b_wartio/code/wartio-connect-gateway.bundle`
(`git clone <bundle> <dir>`, Stand `main` = HEAD, vollständige Historie, Release-Tags).

## Handbuch
`companies/b_wartio/share/engineering/` — Architektur, Runbooks (eines je Alert), Deployment-Prozess,
Post-Mortem-Vorlage und das Post-Mortem `PM-2025-03-sync-outage.md`.
