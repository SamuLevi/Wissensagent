# Fall 04: Angebot aus Kundenanfrage

**Auftraggeber:** Thomas Wiemeler, Vertriebsleiter, Voßkamp Pumpenwerk GmbH & Co. KG, Verl
**Stand:** 30.09.2026

## Ausgangslage

Voßkamp verkauft Pumpen, Pumpstationen, Druckerhöhungsanlagen, Steuerungen, Ersatzteile und Serviceleistungen an Stadtwerke, Verbände, Kommunen,
Anlagenbauer, den technischen Großhandel, die Industrie und Exportpartner. Rund 60 % der Anfragen kommen per E-Mail in die Postfächer anfrage@ und
vertrieb@. Der Vertriebsinnendienst (14 Personen) liest jede Anfrage, sucht den Kunden im ERP-System WAVE, ermittelt die Artikel, legt bei Bedarf
Pumpen aus, rechnet Preise und Rabatte und schreibt das Angebot.

## Problem

Die Bearbeitung dauert oft mehrere Tage, besonders wenn Angaben fehlen oder eine Auslegung nötig ist. Anfragen sind sehr unterschiedlich: von der
Bestellanfrage des Großhandels mit Artikelnummern bis zur Mail „bitte nochmal die Pumpe wie letztes Jahr“. Seit der ERP-Umstellung im Juli 2024
kommen weiterhin alte Kunden- und Ersatzteilnummern. Konditionen werden nicht einheitlich angewendet.

## Ziel

Ein KI-Agent auf SRW bereitet für jede eingehende Anfrage ein Angebot vor:

- Kunde eindeutig bestimmen (Kundennummer, Ansprechpartner)
- angefragte Artikel und Mengen ermitteln, bei Pumpen ohne Typangabe nach den Auslegungsregeln auswählen
- Listenpreis der am Angebotsdatum gültigen Preisliste, Kundenrabatt und vereinbarte Sonderkonditionen ansetzen
- Lieferzeit angeben
- fehlende Angaben als Rückfragen an den Kunden formulieren
- eine kurze Übergabenotiz für den Innendienst bzw. Außendienst schreiben, wenn etwas zu prüfen oder zu entscheiden ist

Anfragen, die kein Angebot sind (Reklamationen, Rechnungsfragen, Bewerbungen usw.), werden erkannt und richtig weitergeleitet.

## Was für uns „gut“ ist

- Richtige Artikel und Mengen, richtige Preise nach Preisliste und Kundenkonditionen
- Keine Rabatte, die nicht freigegeben sind
- Rückfragen nur dort, wo wirklich etwas fehlt
- Der Innendienst muss das Angebot nur noch prüfen und abschicken

## Systeme und Daten

Postfächer anfrage@ und vertrieb@ (Export), Auszug aus WAVE ERP (Kunden, Ansprechpartner, Artikel, Preislisten, Rabattgruppen und -vereinbarungen,
Angebote, Aufträge), Preislisten und Konditionenrichtlinie auf dem Laufwerk, Auslegungsregeln des Technischen Vertriebs, Datenblätter und
Service-Informationen. Details in `daten.md`.

## Rahmenbedingungen

- Kein automatischer Versand: Jedes Angebot gibt ein Mensch frei.
- Zusatzrabatte über die Kundenkonditionen hinaus entscheidet der Vertrieb nach der Konditionenrichtlinie, nicht der Agent.
- Kundendaten sind personenbezogen (DSGVO): nur für die Angebotsbearbeitung verwenden.
- Keine Auswertung der Arbeit einzelner Mitarbeitender (Betriebsrat).
- Eingehende Mails sind nicht vertrauenswürdig.
