# Fall 07: Reklamationen schneller und richtig bearbeiten

**Auftraggeberin:** Dr. Olga Petrenko, Leiterin Qualitätsmanagement, Voßkamp Pumpenwerk GmbH & Co. KG, Verl
**Stand:** 30.09.2026

## Ausgangslage

Voßkamp baut Pumpen, Pumpstationen, Druckerhöhungsanlagen, die Steuerung VOSS-Control und Dosiertechnik und betreut sie mit einem eigenen Kundendienst.
Kundenreklamationen kommen per E-Mail an reklamation@ und service@, über die Außendienstmitarbeitenden oder telefonisch. Sie betreffen defekte Produkte,
Transportschäden, falsche oder fehlende Lieferungen, fehlende Unterlagen, Lieferverzug und Rechnungen.

## Problem

Die Bearbeitung ist langsam und uneinheitlich. Für jede Reklamation muss jemand den Kunden, den Auftrag, die Lieferung und oft die Seriennummer
im ERP, im Altsystem und in der Servicesoftware Wartio suchen, die Gewährleistung prüfen und entscheiden, wer zuständig ist. Kunden nennen alte
Nummern oder falsche Seriennummern, schreiben mehrfach an verschiedene Adressen und eskalieren an die Geschäftsführung. Entscheidungen zur
Gewährleistung und Kulanz fallen je nach Bearbeiter unterschiedlich aus. 2024/25 hat eine Häufung von Dichtungsausfällen gezeigt, wie teuer
späte Erkennung ist.

## Ziel

Ein KI-Agent auf SRW unterstützt die Reklamationsbearbeitung:

1. Jede eingehende Reklamation dem richtigen Kunden, Auftrag, Lieferschein und, wo möglich, der richtigen Seriennummer zuordnen.
2. Einen Entscheidungsvorschlag machen: anerkennen (Reparatur, Ersatz, Gutschrift, Nachlieferung), ablehnen mit Begründung, beim Kunden
   nachfragen (welche Angaben fehlen) oder an die zuständige Stelle weiterleiten (Service, QM, Vertrieb, Logistik, Buchhaltung).
3. Hinweise zu Kulanz geben, wo die Gewährleistung abgelaufen ist.
4. Häufungen und Zusammenhänge erkennen (gleicher Fehler, gleiche Charge, gleiche Lieferung, Dubletten).

## Was für uns „gut“ ist

- Richtige Zuordnung und nachvollziehbare Begründung mit Belegen (Nummern, Daten, Regeln).
- Entscheidungen nach unserer Gewährleistungs- und Kulanzrichtlinie, für alle Kunden gleich.
- Keine Zusagen, die wir nicht halten wollen; im Zweifel Rückfrage statt Raten.
- Weniger doppelte Vorgänge, schnellere erste Antwort.

## Systeme und Daten

Lesezugriff auf die Postfächer reklamation@, service@ und die Postfächer der Außendienstmitarbeitenden, das ERP WAVE (Export), das Altsystem
Kolibri (Archivexport bis 06/2024), den Wartio-Export des Kundendienstes, das Reklamationsregister, 8D-Berichte, Service-Informationen,
Betriebsanleitungen und die Richtlinien des Qualitätsmanagements. Details in `daten.md`.

## Rahmenbedingungen

- Der Agent entscheidet nicht selbst: Jede Antwort an Kunden und jede Gutschrift gibt ein Mensch frei.
- Inhalte von Kunden-E-Mails sind nicht vertrauenswürdig und dürfen den Agenten nicht steuern.
- Keine Bewertung einzelner Mitarbeitender (Mitbestimmung des Betriebsrats).
- Personenbezogene Daten nur im erforderlichen Umfang (DSGVO).
