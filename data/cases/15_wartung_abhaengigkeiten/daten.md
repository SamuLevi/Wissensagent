# Daten und Zugänge — Fallstudie 15

## Update-Warteschlange
`companies/b_wartio/tracker/dependency-updates/`:
- `dashboard.jsonl` — eine Zeile je offener Vorschlag (`id`, `repo`, `path`, `package`, `current`, `proposed`,
  `update_type`, `status`, `opened`, `title`).
- `DEP-NNN/` — je Vorschlag der vorgeschlagene Manifest-/Lockfile-Stand (`requirements.in`, bzw. `package.json` +
  `package-lock.json`, bzw. `requirements-device.txt` + Diff) und eine kurze PR-Beschreibung.

## Code (zum Installieren und Testen)
`companies/b_wartio/code/wartio-platform.bundle`, `companies/b_wartio/code/wartio-connect-gateway.bundle`
(`git clone <bundle> <dir>`, Stand `main` = HEAD, vollständige Historie). Manifeste und Lockfiles liegen im Code
(siehe Systemlandschaft).

## Policy & Kontext
`companies/b_wartio/share/engineering/dependency-update-policy.pdf`,
`companies/b_wartio/share/engineering/deployment-process.md`, `renovate.json` im Repo.
