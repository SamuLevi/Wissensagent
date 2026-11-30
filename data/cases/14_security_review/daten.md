# Daten und Zugänge — Fallstudie 14

Wo die für das Security-Review relevanten Daten liegen. (Was dort zu finden ist, ist Teil der Aufgabe — hier steht
nur *wo*.)

## Code
- `companies/b_wartio/code/wartio-platform.bundle` — Monorepo (Backend, Connect, Web, Mobile, Deploy, Docs).
- `companies/b_wartio/code/wartio-connect-gateway.bundle` — Gateway-Agent (Python) + IO-Board-Firmware (C).

Auschecken z. B. mit `git clone wartio-platform.bundle wartio-platform`. Der aktuelle Stand ist `main` (HEAD,
Stand 30.09.2026). Tags markieren Releases (`vX.Y.Z`, `mobile-vX.Y.Z` bzw. Firmware `vX.Y.Z` im Gateway-Repo).
Die vollständige Historie ist im Bundle enthalten.

## Sicherheitsunterlagen
- `companies/b_wartio/share/security/pentest_report_2026-05-04.pdf`
- `companies/b_wartio/share/security/vulnerability-management-policy.pdf`
- `companies/b_wartio/share/security/secure-coding-guideline.pdf`

## Interner Tracker
- `companies/b_wartio/tracker/security/issues.jsonl` — bekannte und akzeptierte Risiken (nicht erneut als neu
  melden) sowie behobene Pentest-Findings.
- `companies/b_wartio/tracker/security/README.md` — Statuswerte erklärt.

## Kontext
- `companies/b_wartio/share/engineering/` — Architekturüberblick, Runbooks, Deployment-Prozess, Post-Mortems.
- Abhängigkeits-Manifeste liegen im Code: `backend/requirements.txt`, `backend/requirements-dev.txt`,
  `connect/requirements.txt`, `web/package.json` + `web/package-lock.json`, `mobile/package.json` +
  `mobile/package-lock.json`, `wartio-connect-gateway/agent/requirements-device.txt`.
