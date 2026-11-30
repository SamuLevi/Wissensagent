**Datum:** 2026-09  
**Ort:** Lütkemeier + Brandes Ingenieurgesellschaft mbH, Hannover – IT-Abteilung, Besprechungsraum 3  
**Dauer:** ca. 1 Stunde 15 Minuten  

---  

**Interviewer:** Können Sie bitte kurz den aktuellen Stand der DMS-Migration bei L+B schildern?  

**Oliver Winter:** Die Migration von den klassischen Windows-Laufwerken G: und H: auf das neue Dokumenten-Management-System Docuvault wurde am 15. September 2025 produktiv geschaltet (Go-live). Der Umfang lässt sich in drei Hauptkategorien einteilen:  

1. **Abgeschlossene Projekte bis 15. September 2024** – Diese wurden vollständig auf G: archiviert und **nicht** in Docuvault importiert. Der Grund ist, dass das Projekt-Archivierungskonzept bis zu diesem Stichtag noch nicht finalisiert war. Der aktuelle Speicherverbrauch auf G: liegt bei circa 12 TB, davon etwa 7 TB aktiv genutzte Projektordner.  

2. **GF-Ablagen (H:)** – Alle strukturierten Ordner, die nach dem 15. September 2024 erstellt wurden, wurden in das Docuvault-Repository migriert. Die Migration erfolgte über das vom Hersteller bereitgestellte Import-Tool, das die Metadaten gemäß DIN ISO 9001 : 2015 anlegt. Der aktuelle Inhalt von H: beträgt rund 4,3 TB, wovon etwa 2,8 TB bereits im Docuvault verfügbar sind.  

3. **_Migration_Rest** – Dieser temporäre Ordner enthält Dateien, bei denen das Import-Tool aufgrund von Zeichen-Encoding-Problemen (z. B. kaputte Umlaute, fehlerhafte UTF-8-Sequenzen) den Vorgang abgebrochen hat. Der Ordner umfasst etwa 850 GB, verteilt auf rund 4 200 Einzeldateien.  

**Interviewer:** Wie gehen Sie mit den noch vorhandenen Daten auf G: um?  

**Oliver Winter:** G: ist technisch nach wie vor ein schreibfähiges Netzlaufwerk. Wir haben die Schreibrechte **nicht** global gesperrt, weil mehrere Fachbereiche (z. B. Wasserbau-Projektleitung, Bauüberwachung) noch aktiv auf dort abgelegte Dokumente zugreifen. Die aktuelle Berechtigungssituation ist wie folgt:  

- **Domain-Group „Projektleitung“** – Vollzugriff (Lesen/Schreiben/Ändern) auf alle Ordner unter G:\Projekt\*  
- **Domain-Group „Bauüberwachung“** – Schreibrechte nur auf Unterordner G:\Projekt\Bau\*  
- **Domain-Group „Controlling“** – Leserechte ausschließlich  

Damit arbeiten derzeit schätzungsweise 35 Mitarbeiter parallel auf G:, vorwiegend in den Bereichen Projektplanung und Ausführungsüberwachung.  

**Interviewer:** Sie erwähnten, dass einige Teams weiterhin auf G: arbeiten. Gibt es konkrete Beispiele?  

**Oliver Winter:** Ja, zum Beispiel:  

- Das Team „Stadtwasser-Erweiterung 2023“ nutzt noch das Verzeichnis G:\Projekt\Stadtwasser\Erweiterung2023\Entwurfsunterlagen, weil dort noch 120 DWG-Dateien (je ca. 15 MB) liegen, die wegen fehlender Metadaten nicht automatisch nach Docuvault migriert wurden.  

- Die Abteilung „Bauleitung Nord“ hat noch etwa 2 TB an Baustellen-Protokollen (PDF, DOCX) im Pfad G:\Projekt\Bau\Nord\Protokolle, weil das automatische Tag-Mapping für das Attribut „Bauabschnitt“ im Docuvault-Import-Script nicht korrekt konfiguriert war.  

**Interviewer:** Wie schätzen Sie den Aufwand ein, diese Restdaten zu bereinigen?  

**Oliver Winter:** Eine grobe Schätzung:  

- **Identifikation** der fehlerhaften Dateien (Umlaut-Problematik, falsche Dateiendungen) – ca. 120 Personentage (PT) bei manueller Durchsicht und Skript-Unterstützung.  

- **Korrektur** des Encoding-Problems (z. B. Umwandlung von ISO-8859-1 nach UTF-8) – etwa 60 PT.  

- **Neu-Import** in Docuvault inkl. Metadaten-Anreicherung – weitere 80 PT.  

Insgesamt also rund 260 PT, verteilt auf drei Monate bei Vollauslastung des IT-Teams.  

**Interviewer:** Gibt es bekannte Fehlstellen bei der Ablage von Personaldateien?  

**Oliver Winter:** Ja. Im Rahmen der internen Audit-Nachbereitung (Mai 2026) haben wir festgestellt, dass in G:\Personal\* einige Personalakten (PDF, XLSX) fälschlicherweise im Projektordner abgelegt wurden, z. B. im Verzeichnis G:\Projekt\Stadtwasser\Erweiterung2023\Personal. Das betrifft circa 180 Dateien, insgesamt etwa 12 GB. Die betroffenen Dateien besitzen keine korrekten Zugriffsrechte (nur Leserechte für die Projekt-Group, nicht für HR).  

**Interviewer:** Haben Sie bereits Maßnahmen ergriffen, um diese falschen Ablagen zu korrigieren?  

**Oliver Winter:** Wir haben ein Ad-hoc-Skript eingesetzt, das nach dem Muster „*Personal*“ im Pfad sucht und die betroffenen Dateien in H:\Personal\* verschiebt. Der Vorgang ist jedoch nur zu 65 % abgeschlossen, weil das Skript bei Pfaden mit Umlauten (z. B. „Müller“) abstürzt. Die restlichen 35 % müssen manuell nachbearbeitet werden. Aufgrund anderer Prioritäten (z. B. Netzwerk-Upgrade 2027) blieb die Aufgabe bisher unvollendet.  

**Interviewer:** Wie ist die aktuelle Berechtigungsstruktur für Docuvault?  

**Oliver Winter:** Docuvault nutzt ein rollenbasiertes Zugriffskontrollmodell (RBAC) gemäß DIN ISO 27001. Die wichtigsten Rollen sind:  

- **Administrator** – Vollzugriff, inkl. Berechtigungs- und Metadaten-Management.  

- **Projektleiter** – Lese- und Schreibrechte auf alle Dokumente des zugewiesenen Projekts, inkl. Versionierung.  

- **Mitarbeiter** – Nur Leserechte, kann Dokumente prüfen, aber nicht ändern.  

- **Externe Partner** – Gast-Account mit eingeschränktem Zugriff auf freigegebene Ordner.  

Alle Rollen werden über das Active-Directory (AD) synchronisiert; das bedeutet, dass Änderungen in AD automatisch in Docuvault reflektiert werden.  

**Interviewer:** Sie haben erwähnt, dass die G:-Laufwerke noch nicht schreibgeschützt sind. Gibt es offizielle Vorgaben, die das ändern?  

**Oliver Winter:** Laut der internen Prozessbeschreibung „DMS-Transition 2025-2027“ (Abschnitt 4.2) sollte G: nach vollständiger Migration in den Read-Only-Modus versetzt werden. In der Praxis haben wir jedoch festgestellt, dass die Vorgabe **nicht** vollständig umgesetzt wurde. Der Grund ist, dass im Migration-Plan die Abschaltung von G: erst nach erfolgreichem Abschluss aller Restmigrationen vorgesehen war – ein Termin, der bislang nicht erreicht ist.  

**Interviewer:** Gibt es also eine Diskrepanz zwischen offizieller Prozessbeschreibung und aktueller Praxis?  

**Oliver Winter:** Genau. Die Prozessbeschreibung legt fest, dass G: ab dem 1. Januar 2027 schreibgeschützt sein muss. Wir befinden uns jedoch noch im Jahr 2026, und die noch offenen Restmigrationen (Umlaut-Fehler, Personaldateien) verhindern das Abschalten.  

**Interviewer:** Wie stehen Sie zu einer KI-basierten Lösung, die eventuell auf die Restdaten zugreift?  

**Oliver Winter:** Ich betone ausdrücklich, dass jede KI-Lösung **nur lesend** auf die Daten zugreifen darf. Das System darf **keine** Berechtigungen umgehen, also weder Schreib- noch Änderungsrechte erhalten. Die KI-Komponente könnte z. B. über eine API-Schnittstelle (REST, OAuth 2.0) lesend auf Docuvault-Repository und auf G: zugreifen, um Metadaten zu extrahieren und Vorschläge zur automatischen Korrektur zu generieren.  

- **Zugriffsmodus:** `GET /documents/{id}` – read-only, keine `PUT`/`POST`.  

- **Authentifizierung:** Token-basiert, mit Zeit-Limited-Scope (max. 24 h).  

- **Audit-Log:** Jeder Zugriff wird in Docuvault-Audit-Log und im Windows-Event-Log von G: protokolliert.  

Ein solches Vorgehen würde den Vorgaben des IT-Sicherheitskonzepts entsprechen und gleichzeitig die Analyse der Restdaten beschleunigen.  

**Interviewer:** Können Sie ein konkretes Beispiel nennen, wie die KI-Lösung Ihnen helfen könnte?  

**Oliver Winter:** Angenommen, die KI analysiert den Ordner _Migration_Rest_ und identifiziert 1 200 Dateien mit fehlerhaften Umlauten. Sie könnte automatisch ein Mapping vorschlagen, das die fehlerhaften Zeichen („Ã¼“, „Ã¤“) durch korrekte UTF-8-Entsprechungen („ü“, „ä“) ersetzt. Der Vorschlag würde dann in einem Review-Ticket (z. B. im Aufgabenliste-System) zur manuellen Freigabe bereitgestellt.  

**Interviewer:** Wie würden Sie die aktuelle Datenmenge in den einzelnen Bereichen quantifizieren?  

**Oliver Winter:** Zusammengefasst:  

| Bereich                     | Speicher (GB) | Anzahl Dateien | Status                     |
|-----------------------------|---------------|----------------|---------------------------|
| G: – Projektarchive ≤ 15.09.2024 | 12 000         | ≈ 1 800 000   | Aktiv, Schreibrechte vorhanden |
| H: – GF-Ablagen (nach Migration) | 4 300          | ≈ 650 000     | Teilweise im Docuvault, Rest in _Migration_Rest |
| _Migration_Rest_            | 850           | ≈ 4 200        | Importfehler, Umlaute      |
| Personaldateien (falsch)   | 12            | ≈ 180          | Fehlablage, Berechtigungsproblem |

**Interviewer:** Welche Prioritäten setzen Sie momentan?  

**Oliver Winter:** 1. **Abschluss der Umlaut-Korrektur** – automatisiertes Skript mit Logging.  
2. **Finalisierung der Personaldateien-Bereinigung** – manuelle Nacharbeit nach Skript-Fehlschlag.  
3. **Einrichtung des Read-Only-Modus für G:** – nach Abschluss von 1. und 2.  
4. **Evaluierung einer KI-Lösung** – ausschließlich lesend, mit Audit-Log-Integration.  

**Interviewer:** Vielen Dank für die ausführlichen Ausführungen.  

**Oliver Winter:** Gern geschehen. Sollten weitere Details zu den technischen Abläufen nötig sein, stehe ich zur Verfügung.
