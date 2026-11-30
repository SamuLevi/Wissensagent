# Minecraft Knowledge Platform – Forschungsprototyp
## Start (Mac/Linux, Python 3.11/3.12)
Aus dem Repository:
```bash
cd minecraft
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```
Zuerst ohne LLM und ohne Datenbanken inventarisieren:
```bash
python -m house.worker --enqueue c_luetkemeier_brandes --mode inventory --once
uvicorn house.api:app --host 127.0.0.1 --port 8080
```
Portal: http://127.0.0.1:8080, API: /docs. Für Indexierung Passwort in .env ändern, MODEL_MODE=local (nur lexikalischer Hash-Demo, keine echte semantische Extraktion) oder openai (echte Embeddings/Claims, ausdrückliche Datenfreigabe ALLOW_EXTERNAL_DATA=true und API-Key erforderlich).
```bash
docker compose up -d
python -m house.worker --enqueue c_luetkemeier_brandes --mode incremental --limit 20 --once
# Für Dashboard-Aufträge separat:
python -m house.worker
```
Bei Änderung der Konfiguration API und Worker neu starten. Bei Bedarf Worker über cron regelmäßig mit --enqueue COMPANY --mode incremental --once starten. --once verarbeitet genau einen wartenden Auftrag, ggf. einen älteren. Ohne Worker bleiben Dashboard-Aufträge in der Warteschlange.
Tests: `python -m pytest`.
## Architektur
Originaldateien → Inventar (SHA256, Herkunft, Mandant, Status) → Parser → Normalisierung → Chunks → Klassifikation und Claim-Extraktion → Neo4j + ChromaDB. SQLite speichert Jobs, Manifest und Usage; später PostgreSQL/Redis für Mehrbenutzerbetrieb.
Default DATA_ROOT ist data/companies, nicht data/cases oder data/world. Keine Vermischung von Aufgabenbriefings oder externen Testdaten mit Unternehmenswissen. Interview-/Prozessunterlagen aus cases nur nach expliziter Prüfung als Quellen übernehmen. Der Datensatz enthält drei Unternehmen. Die MD-Kopfblöcke werden bei YAML-Frontmatter übernommen; andere Header bleiben als Text erhalten. EML-Anhänge werden inventarisch genannt, nicht automatisch extrahiert. Bilder, Scans, ZIP und ältere Office-Formate sind noch nicht unterstützt. PDF-Seiten ohne Text werden als OCR-Bedarf markiert. Große Dateien >30 MB werden nicht geparst.
## Sicherheit und Grenzen
Dieses Portal ist ausschließlich für lokalen Einzelbenutzerbetrieb mit fiktiven/freigegebenen Testdaten bestimmt. Keine Authentifizierung, keine echten ACLs. Pfad- und Inhaltsfilter sind konservative Quarantäneheuristiken und kein Datenschutz-Nachweis; falsch abgelegte vertrauliche Daten können unentdeckt bleiben. Kein Versand an externe Modelle ohne opt-in. E-Mails/Originaldateien vor externen Modellaufrufen prüfen. Das Repository ist öffentlich; keine realen Unternehmensdaten oder Schlüssel committen.
Dokument-IDs sind mandant+pfad, Version ist SHA256; doppelte Dateien bleiben als separate Quellen erhalten, noch kein Cross-File-Embedding-Cache. Chunks werden nur nach vollständiger Verarbeitung eines Dokuments in der API sichtbar. Änderungen/Entfernungen werden beim nächsten Scan erkannt. Keine atomare Transaktion über zwei Datenbanken, kein historischer Versionsvergleich; verwaiste Daten anderer Modellprofile erfordern Wartung. Bei Worker-Abbruch bleibt ein running-Job stehen und muss nach Verifikation, dass kein Worker mehr aktiv ist, manuell zurückgesetzt werden. Kein automatischer Retry oder Budgetlimit. Vor größerem Import Stichprobe und tatsächliche Preise prüfen. Kostenwerte sind modellbasiert in USD, keine Infrastrukturkosten; unbekannte Preise bleiben null.
SRW: siehe agents/README.md. Ohne Bridge zeigt der Chat ausschließlich Retrieval-Belege, keine erfundene KI-Antwort. Die Agentenimplementierung, SRW-Live-Test, produktive Authentifizierung und Ende-zu-Ende-Lasttests stehen aus.
