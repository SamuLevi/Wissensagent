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
Dokument-IDs sind mandant+pfad, Version ist SHA256; doppelte Dateien bleiben als separate Quellen erhalten, noch kein Cross-File-Embedding-Cache. Chunks werden nur nach vollständiger Verarbeitung eines Dokuments in der API sichtbar. Änderungen/Entfernungen werden beim nächsten Scan erkannt. Keine atomare Transaktion über zwei Datenbanken, kein historischer Versionsvergleich; verwaiste Daten anderer Modellprofile erfordern Wartung. Beim Neustart des Workers werden unterbrochene Aufträge erkannt und der Dokumentstatus für die nächste inkrementelle Verarbeitung zurückgesetzt. Kein automatischer Retry oder garantierter monetärer Budgetdeckel. Vor größerem Import Stichprobe und tatsächliche Preise prüfen. Kostenwerte sind modellbasiert in USD, keine Infrastrukturkosten; unbekannte Preise bleiben null.
SRW: siehe agents/README.md. Ohne Bridge arbeitet Steve eigenständig: im lokalen Modus als extraktive Vorschau, im OpenAI-Modus mit Retrieval, Graph-Erweiterung und belegter LLM-Antwort. Die Agentenimplementierung, SRW-Live-Test, produktive Authentifizierung und Ende-zu-Ende-Lasttests stehen aus.

## Schnellstart ohne SRW, Docker oder API-Key
```bash
cd minecraft
bash start-preview.sh --sample
```
Portal: http://127.0.0.1:8080. Frage z.B. "Welche Hotelkosten gelten in kleinen Städten?" Für den echten L+B-Test: `bash start-preview.sh c_luetkemeier_brandes` (30 Dateien aus share/Docuvault/Unternehmen, sämtliche Dateien inventarisiert). SQLite-Vorschau ist ausschließlich für lexikalische Suche und Zitate, kein Neo4j/Chroma/semantisches LLM. Die Demo-Daten sind fiktiv und getrennt. Wähle im Portal den korrekten Mandanten. Stoppen mit Ctrl+C.
## Echter eigenständiger Wissensagent
1. Python 3.11/3.12, Docker Desktop, .env (siehe oben).
2. In .env: MODEL_MODE=openai, STORE_MODE=dual, ALLOW_EXTERNAL_DATA=true, OPENAI_API_KEY und lokales NEO4J_PASSWORD setzen. SRW_BRIDGE_URL leer lassen. Preise optional eintragen, keine Schlüssel committen.
3. INGEST_PREFIX=share/Docuvault/Unternehmen für die erste Stichprobe; später leer lassen. `docker compose up -d`; `python -m house.worker --enqueue c_luetkemeier_brandes --mode incremental --limit 30 --once`; dann API und optional den dauerhaften Worker starten.
4. Steve sucht Chunks, holt Claims und begrenzte verbundene Quellen, erzeugt eine Antwort mit überprüften Quellen-IDs und protokolliert Modellnutzung. Das ist noch kein SRW-Multiagentensystem. Quellen-ID-Validierung beweist nicht automatisch semantische Korrektheit.
5. Für den Umstieg von der Vorschau: eigene State-Verzeichnisse verwenden. Die Modellprofile unterscheiden sich. Für große Datenmengen und echten Betrieb ausschließlich dual verwenden.
## SRW
SRW ist separat zu deployen (siehe https://superhuman-remote-worker.com/architecture). Die Konfigurationsseite stellt keine laufende Installation bereit. Hochschulinfrastruktur prüfen; keine externe Freigabe des lokalen, nicht authentifizierten Portals. SRW später über die vereinbarte Bridge anbinden.

## Einfacher Start des echten KI-Prototyps
Python 3.11/3.12 und laufendes Docker Desktop erforderlich. Aus minecraft/: `bash start.sh`.
Das Skript installiert Bibliotheken, fragt den OpenAI-Schlüssel verdeckt ab, erzeugt ein lokales Neo4j-Passwort, bittet um Freigabe externer Modellverarbeitung, startet die Datenbanken, prüft deren Verbindung und startet Portal + Worker. Auf Wunsch startet ein auf 20 L+B-Dokumente im Ordner share/Docuvault/Unternehmen begrenzter Auftrag. Weitere Dateien können im Portal hochgeladen oder per Pipeline-Auftrag eingelesen werden. Neue Uploads werden automatisch in die Warteschlange gestellt.
Standardmäßig maximal 400 protokollierte Modellaufrufe pro Auftrag, maximal 80 Chunks pro Dokument. Bei Erreichen der Aufrufgrenze pausiert der Job; ein weiterer inkrementeller Auftrag setzt fort. Keine garantierte Geldgrenze; fehlgeschlagene API-Aufrufe können Kosten verursachen. Die tatsächlichen Preise sind in .env konfigurierbar. Ein einziger Worker hält eine lokale OS-Dateisperre und setzt unterbrochene Verarbeitungen beim Neustart zurück. Verarbeitungsjobs zeigen Tokens und bekannte Kosten separat.
`docker compose stop` hält nur die Datenbanken an, nicht deren Datenvolumes. SRW ist optional. Nicht im Internet freigeben.

## Kostenloser KI-Betrieb mit Ollama (16 GB RAM)
Installiere Ollama von https://ollama.com/download/mac und öffne die App. Docker Desktop muss laufen. Python 3.11 oder 3.12 ist erforderlich.
Aus minecraft/: `bash start-ollama.sh`. Das Skript lädt Qwen3 4B Instruct und BGE-M3 herunter, konfiguriert eine ausschließlich lokale Modell-API (127.0.0.1:11434), startet Neo4j/ChromaDB und das Portal. Keine API-Keys, keine externe Modellverarbeitung und keine SRW-Bridge im Ollama-Modus.
Die erste optionale Stichprobe umfasst maximal 10 L+B-Dokumente. Das Chat-Kontextfenster ist auf 8192 Tokens begrenzt; maximal 4 Retrieval-Treffer und 1 zusätzlicher Graph-Beleg. Modellaufrufe und Tokenzahlen werden erfasst; lokale API-Kosten sind 0 USD, Stromkosten nicht erfasst. Falls Ollama keinen Tokenwert zurückgibt, bleibt er unbekannt.
Ollama-Modus hat getrennte SQLite-Daten und Docker-Volumes. Falls der frühere Compose-Stack läuft, zuerst `docker compose stop` ausführen (Portkonflikt vermeiden). Zum Stoppen der lokalen Datenbanken: `docker compose -p minecraft-ollama stop`. Nicht beide Stacks gleichzeitig betreiben. Ollama benötigt macOS 14+; Intel-Macs laufen laut Ollama nur auf CPU und sind erheblich langsamer. Auf Apple Silicon Ollama nativ starten, nicht im Docker-Container. Docker-RAM nach Bedarf auf ca. 4 GB beschränken.
Die lokale Qualität ist zu evaluieren; die Offline-Vorschau ohne LLM bleibt getrennt. Der OpenAI-Modus bleibt optional über start.sh. SRW-Multiagenten sind weiterhin eine spätere Integration.
