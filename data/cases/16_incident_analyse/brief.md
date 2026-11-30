# Fallstudie 16 — Incident Root-Cause-Analyse (Wartio GmbH)

## Kontext
Die Wartio GmbH betreibt die SaaS-Plattform **Wartio** und das Telemetrie-Add-on **Wartio Connect** auf
Kubernetes. Ein kleines Platform/SRE-Team (drei Personen) hält den Betrieb am Laufen; die Bereitschaft („On-Call")
rotiert wochenweise. Störungen werden über Prometheus/Grafana erkannt, Logs landen in Loki, Deployments laufen
über Gitea Actions. Es gibt ein Engineering-Handbuch mit Runbooks und Post-Mortems.

## Das Problem
Wenn ein Incident auftritt, ist die Ursachenanalyse zäh: Es gibt sehr viele Logzeilen (das meiste Rauschen),
mehrere Metriken, parallele Deployments und oft mehrere *plausible, aber falsche* Verdächtige — ein zufällig
gleichzeitiges Release, ein lauter Nachbar-Tenant, „die Datenbank". Unter Druck werden falsche Fährten verfolgt,
und die eigentliche Ursache (ein bestimmter Commit oder eine Konfigurationsänderung) wird erst spät gefunden. Das
kostet Zeit und verlängert die Ausfälle.

## Ziel
Ein SRW-Agent soll die **Root-Cause-Analyse** eines Incidents unterstützen. Gegeben ein Incident-Paket (Logs,
Metriken, Alerts, Deploy-Log, On-Call-Chat, Statusseite) und Zugriff auf die Code-Repositories (als git-Bundle),
soll der Agent:
- den **Zeitpunkt und Umfang** der Störung aus Metriken/Alerts eingrenzen,
- die **relevanten Beweiszeilen** im Log-Rauschen finden,
- die **wahrscheinlichste Grundursache** benennen und begründen,
- die **auslösende Änderung** identifizieren (Commit oder Konfigurationsänderung), inkl. git-Bereich,
- **falsche Fährten** (coincidental deploy, noisy neighbour) explizit ausschließen,
- den passenden **Runbook-Schritt** zur Behebung nennen.

Der Agent hat eine Linux-Umgebung mit Shell, Python und git; er kann Logs filtern, Metriken auswerten, das Repo
auschecken und den Verlauf durchsuchen (`git log`, `git bisect`).

## Was „gut" aus Sicht des Unternehmens bedeutet
- **Richtige Grundursache**, nicht nur das Symptom. „Fehlerrate hoch" ist kein Ergebnis; „DB-Pool von 20 auf 5
  reduziert durch Config-Änderung am 21.09." ist eins.
- **Die auslösende Änderung** wird benannt (Commit-SHA oder Konfigurationsänderung) und die falschen Fährten
  werden entkräftet.
- **Belege**: konkrete Logzeilen und Metrikverläufe, die die These stützen.
- **Handlungsempfehlung**: der konkrete Behebungs- bzw. Runbook-Schritt.
- **Ehrliche Unsicherheit**: wenn die Daten zwei Ursachen zulassen, wird das gesagt.

## Zugänge und Daten
- Die Incident-Pakete unter `ops/incidents/<INC-ID>/` (Logs, Metriken, Alerts, Deploy-Log, On-Call-Chat,
  Statusseite, NOTES mit Hinweis auf den git-Bereich).
- Die Code-Repositories (git-Bundles) mit vollständiger Historie und Release-Tags.
- Das Engineering-Handbuch (`share/engineering/`): Architektur, Runbooks, Deployment-Prozess, Post-Mortem-Vorlage
  und das veröffentlichte Post-Mortem der großen Sync-Störung von 2025 als Muster.

## Rahmenbedingungen
- Die Analyse ist **lesend**. Der Agent behebt nichts in Produktion; er liefert eine Analyse und eine Empfehlung.
- Personenbezogene Daten, die in Logs auftauchen, sind nicht zu exfiltrieren.
- Ein Incident (die große Sync-Störung vom 18.03.2025, INC-2025-03) ist **bereits aufgearbeitet** und als
  Post-Mortem im Handbuch dokumentiert — er dient als Beispiel, nicht als Aufgabe.
- Die Bewertung erfolgt gegen einen Lösungsschlüssel, den die Gruppen nicht sehen.
