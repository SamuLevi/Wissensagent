# daten.md  
*Fallpaket: Support-Triage (Fall 03)*  
*Datum: 30.09.2026*  

---

## 1. Überblick der zur Verfügung stehenden Datenquellen  

| Bereich | Pfad (relativ zum Projekt-Root) | Inhalt | Hinweis |
|--------|--------------------------------|--------|---------|
| **Tracker-Export** | `companies/b_wartio/tracker/` | `issues.jsonl` – alle Issues (inkl. Status, Labels, Zuordnung, Zeitstempel) <br> `comments.jsonl` – Kommentare zu den Issues <br> `labels.json` – Definition aller Labels (Name, Farbe, Beschreibung) <br> `milestones.json` – Meilensteine und zugehörige Issues <br> `users.json` – Nutzer- und Rolleninformationen <br> `README.md` – Kurzbeschreibung des Exports | Stand 30.09.2026 |
| **Support-Mails** | `companies/b_wartio/mail/eml/support@wartio.example/` | Postfach support@ als .eml-Dateien (Ordner INBOX, Sent, Spam; kompletter Header, Body, Anhänge) |  |
| **Produktdokumentation** | `companies/b_wartio/docs_site/` | Aktuelle Seiten (HTML) <br> `de/` – deutschsprachige Dokumentation <br> `versions/4.x/` – Dokumentation zur aktuellen Hauptversion <br> `versions/3.x/` – Legacy-Dokumentation <br> `release-notes/` – Release-Notes je Version <br> `known-issues.html` – Übersicht bekannter Probleme <br> `faq.html` – häufig gestellte Fragen |  |
| **Internes Handbuch** | `companies/b_wartio/share/support/` | Support Handbook (Prozesse, Eskalationsmatrix) <br> Label-Guide (Beschreibung aller im Tracker genutzten Labels) <br> Makros (vor-definierte E-Mail-Templates) <br> Archiv (historische Support-Dokumente) |  |
| | `companies/b_wartio/share/product/` | Roadmaps (geplante Features, Zeitpläne) <br> PRDs (Product Requirements Documents) <br> Feature-Board-Export (aktuelle Feature-Tickets) |  |
| | `companies/b_wartio/share/cs/` | Kundenliste (Kontaktdaten, Vertragsstatus) <br> Churn-Review (Analyse abgewanderter Kunden) <br> QBR-Notizen (Quarterly Business Review) |  |
| **Öffentliche Website** | `companies/b_wartio/web/` | Statische Inhalte der Unternehmens-Website, inkl. Historie der Preisseiten (Preis-Changes, Aktionszeiten) |  |
| **Neu-eingehende Issues (Semester)** | (gleicher Pfad-Aufbau wie Tracker-Export) | Zusätzliche `issues.jsonl`, `comments.jsonl` etc. für das aktuelle Semester | Laufende Updates während des Semesters |

---

## 2. Detaillierte Dateiinhalte  

### 2.1 Tracker-Export  

- **issues.jsonl** – Jede Zeile ist ein JSON-Objekt mit Feldern: `id`, `title`, `description`, `state` (open/closed), `labels` (Array von Label-IDs), `assignee`, `created_at`, `updated_at`, `closed_at`, `milestone_id`, `custom_fields` (z. B. Priorität, betroffene Produktversion).  
- **comments.jsonl** – Zeilenweise Kommentare zu Issues; Felder: `id`, `issue_id`, `author_id`, `body`, `created_at`, `updated_at`.  
- **labels.json** – Definiert `id`, `name`, `color`, `description`. Enthält u. a. Labels wie `bug`, `feature-request`, `support`, `high-priority`, `customer-X`.  
- **milestones.json** – `id`, `title`, `description`, `due_date`, `state`, `issues` (Array von Issue-IDs).  
- **users.json** – `id`, `login`, `name`, `email`, `role` (Developer, Support Engineer, Product Owner, etc.).  
- **README.md** – Kurzbeschreibung des Exports, Hinweis zu Encoding (UTF-8) und Zeilenendungen.

### 2.2 Support-Mails  

- **.eml-Dateien** – Vollständige RFC-822-Nachrichten, inkl. MIME-Teile (Text-/HTML-Body, Anhänge wie Log-Files, Screenshots). Die Dateinamen folgen dem Muster `JJJJ-MM-TT_<ID>.eml`; Threads lassen sich über `Message-ID`, `In-Reply-To` und `References` rekonstruieren.

### 2.3 Produktdokumentation  

- **de/** – Alle deutschsprachigen Hilfeseiten, strukturiert nach Themen (Installation, Konfiguration, API, Wartio Connect).  
- **versions/4.x/** – Dokumentation der aktuellen SaaS-Version (Feature-Übersichten, API-Referenz, Change-Log).  
- **versions/3.x/** – Legacy-Dokumentation, noch relevant für Kunden, die nicht auf 4.x migriert sind.  
- **release-notes/** – Einzelne Markdown-Dateien pro Release (`v4.3.1.md`, `v4.2.0.md` usw.).  
- **known-issues.md** – Auflistung bekannter Bugs, Work-arounds und Status (open/closed).  
- **faq.md** – Fragen & Antworten zu häufigen Support-Themen (z. B. „Wie richte ich Telemetrie-Daten ein?“).

### 2.4 Internes Handbuch  

- **Support Handbook** – Prozessbeschreibung von Ticket-Erstellung über Erstantwort bis Eskalation. Enthält SLA-Definitionen (z. B. 4 h für High-Priority).  
- **Label-Guide** – Zuordnung von Labels zu Support-Kategorien, Prioritäten und betroffenen Produktbereichen.  
- **Makros** – Vorlagen für Standardantworten (z. B. Passwort-Reset, Lizenz-Erneuerung).  
- **Archiv** – Historische Support-Richtlinien, abgelaufene Makros.  

- **Product Share** – Roadmaps (Q1-2027, Q2-2027), PRDs mit Akzeptanzkriterien, Feature-Board-Export (CSV-ähnliche Struktur).  

- **CS Share** – Kundenliste (inkl. Kundensegment, Vertragslaufzeit), Churn-Review (Ursachenanalyse, Maßnahmen), QBR-Notizen (KPIs, Feedback).

### 2.5 Öffentliche Website  

- Statischer HTML- und Asset-Ordner.  
- Unter `pricing/` befinden sich frühere Preis-Tabellen (z. B. `pricing_2023.html`, `pricing_2024.html`). Änderungen in den Preis-Modellen lassen sich anhand der Dateidaten nachvollziehen.

### 2.6 Semester-Updates  

- Neue Issues, Kommentare und Labels werden im gleichen JSONL-Format wie oben bereitgestellt.  
- Die Dateien werden wöchentlich aktualisiert; die aktuelle Version ist zum Zeitpunkt des Downloads immer die neueste.

---

## 3. Nutzungshinweise für das Analyse-Projekt  

1. **Datenintegration**  
   - Kombinieren Sie `issues.jsonl` mit `comments.jsonl` über das Feld `issue_number`.  
   - Verknüpfen Sie Support-Mails (Postfach `support@wartio.example`) mit Issues über `subject`-Matching, die Header `In-Reply-To`/`References` oder durch Analyse von Referenz-IDs im Mail-Body.  
   - Nutzen Sie `users.json` zur Zuordnung von Autoren bzw. Bearbeitern.  

2. **Kategorisierung**  
   - Der **Label-Guide** liefert die offizielle Zuordnung von Labels zu Support-Kategorien (z. B. `support` + `high-priority` = kritisches Kunden-Ticket).  
   - Die **Produktdokumentation** (insbesondere `known-issues.md` und `faq.md`) dient als Referenz für mögliche Ursachen und Standard-Work-arounds.  

3. **Zeitreihen-Analyse**  
   - Durch die Kombination von Issue-Zeitstempeln (`created_at`, `closed_at`) und Mail-Datum-Feldern können Sie Durchlaufzeiten und SLA-Einhaltung messen.  
   - Preis-Historie aus der Website ermöglicht die Untersuchung von Preis-Änderungen im Zusammenhang mit Ticket-Volumen.  

4. **Kunden- und Churn-Bezug**  
   - Die Kundenliste aus `share/cs/` liefert Kundensegmente, die mit einzelnen Issues verknüpft werden können (z. B. über `customer-X`-Label).  
   - Churn-Review-Dokumente unterstützen die Bewertung, ob ungelöste Support-Probleme zu Kundenabwanderungen führen.  

5. **Roadmap-Abgleich**  
   - Vergleichen Sie aktuelle Issues mit den geplanten Features aus den Roadmaps, um Lücken zwischen Kunden-Bedarf und Produkt-Planung zu identifizieren.  

---

## 4. Hinweis zur Weiterverarbeitung  

- Alle JSON-LZeilen-Dateien (JSONL) können zeilenweise eingelesen werden; sie enthalten keine übergeordneten Container.  
- Die .eml-Dateien sollten mit einem MIME-Parser geöffnet werden, um Text- und HTML-Body sowie Anhänge zu extrahieren.  
- Die Dokumentationsseiten liegen im gängigen Markdown-Format; sie lassen sich leicht in HTML rendern oder mit Text-Analyse-Tools verarbeiten.  

---  

*Ende des Dokuments*
