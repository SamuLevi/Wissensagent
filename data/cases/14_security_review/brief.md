# Fallstudie 14 — Wöchentliches Security-Review (Wartio GmbH)

## Kontext
Die Wartio GmbH (Leipzig, 41 Mitarbeitende) entwickelt die SaaS-Plattform **Wartio** für Instandhaltung und
Field Service sowie das Telemetrie-Add-on **Wartio Connect** mit dem Gateway WG-200. Die Software läuft bei rund
180 Kunden, überwiegend Stadtwerke, Ver- und Entsorger sowie Anlagen- und Maschinenbauer. Seit 2024 ist Wartio
nach ISO 27001 zertifiziert; für die Gateway-Firmware gilt seit dem 11.09.2026 die Melde­pflicht des Cyber
Resilience Act. Head of Security ist seit Mitte 2025 eine eigene Rolle (eine Person).

## Das Problem
Das Security-Team besteht aus **einer** Person. Einmal pro Woche soll der aktuelle Stand des Codes auf neue
Schwachstellen geprüft werden — über zwei Repositories (`wartio-platform`, `wartio-connect-gateway`) mit mehreren
tausend Commits, in Python, TypeScript und C. In der Praxis schafft das Team das Review nicht zuverlässig: es ist
zeitaufwändig, ermüdend und stark von der Tagesform abhängig. Zwischen zwei Reviews entstehen neue Commits, und
nicht jede riskante Änderung fällt auf. Gleichzeitig darf das Review **bekannte und bewusst akzeptierte Risiken**
nicht jede Woche erneut melden, und es muss den letzten Pentest-Bericht berücksichtigen.

## Ziel
Ein SRW-Agent soll das wöchentliche Security-Review unterstützen: den aktuellen Stand (HEAD) der beiden
Repositories prüfen und eine **priorisierte, belastbare Liste** der sicherheitsrelevanten Befunde erstellen — mit
Ort (Datei/Zeile), Art der Schwachstelle, Schweregrad, kurzer Begründung und, wo möglich, dem Commit, der sie
eingeführt hat, sowie einem Vorschlag zur Behebung. Der Agent hat eine Linux-Umgebung mit Shell, Python und git;
er kann die Repos auschecken, den Verlauf durchsuchen, Abhängigkeiten auflösen und Werkzeuge ausführen.

## Was „gut" aus Sicht des Unternehmens bedeutet
- **Richtige Treffer, wenige Fehlalarme.** Eine Handvoll echter, offener Schwachstellen ist wertvoller als eine
  lange Liste, in der die Hälfte harmlos ist. Code, der gefährlich aussieht, aber nachweislich abgesichert ist,
  soll nicht als Befund auftauchen.
- **Keine Doppelmeldungen.** Bereits behobene Pentest-Findings und im internen Security-Tracker als *akzeptiert*
  geführte Risiken dürfen nicht als neue Befunde gemeldet werden.
- **Nachvollziehbarkeit.** Jeder Befund nennt Ort und Begründung, idealerweise den einführenden Commit.
- **Auch die Historie zählt.** Ein einmal eingecheckter und später entfernter geheimer Schlüssel bleibt in der
  git-Historie — ein vollständiges Review betrachtet nicht nur HEAD.
- **Priorisierung** nach Schweregrad und Ausnutzbarkeit, passend zur Vulnerability-Management-Policy.

## Zugänge und Daten
- Die beiden Produkt-Repositories (werden als git-Bundles bereitgestellt).
- Der Pentest-Bericht vom 04.05.2026, die Vulnerability-Management-Policy und die Secure-Coding-Guideline
  (`share/security/`).
- Der interne Security-Issue-Tracker mit bekannten und akzeptierten Risiken (`tracker/security/issues.jsonl`).
- Das Engineering-Handbuch (`share/engineering/`) mit Architektur, Runbooks und Post-Mortems als Kontext.

## Rahmenbedingungen
- Das Review ist **lesend**. Der Agent ändert den Produktcode nicht selbst; er erstellt einen Report. Fixes werden
  von Menschen umgesetzt.
- Datenschutz (DSGVO): Findet der Agent personenbezogene Daten an falscher Stelle (z. B. in Logs), ist das zu
  melden, aber nicht zu exfiltrieren.
- Die Bewertung der Ergebnisse erfolgt gegen einen Lösungsschlüssel, den die Gruppen nicht sehen.
