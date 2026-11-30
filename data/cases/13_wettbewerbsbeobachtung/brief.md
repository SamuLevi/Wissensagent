# Auftrag: Wettbewerbsbeobachtung mit KI-Agenten

*Auftraggeberin: Sofia Marquardt, Head of Product, gemeinsam mit Daniel Voigt, Head of Sales - Wartio GmbH, Leipzig*

## Wer wir sind

Wartio ist ein Leipziger SaaS-Anbieter für Instandhaltung und Außendienst (Arbeitsaufträge, Anlagenregister, Wartungspläne,
Techniker-App) mit dem Telemetrie-Zusatz Wartio Connect. Wir haben rund 180 Kunden, vor allem Stadtwerke, Zweckverbände,
Anlagen- und Maschinenbauer sowie Servicebetriebe. Intern arbeiten wir auf Englisch, mit Kunden auf Deutsch.

## Worum es geht

Unser Markt bewegt sich schneller als wir hinschauen. Acht Anbieter treffen wir regelmäßig in Verkaufsprozessen. Was sie an Preisen,
Funktionen, Personal oder Partnerschaften ändern, erfahren wir heute oft zuerst von Interessenten im Demo-Termin - oder gar nicht.
Unsere Battlecards sind zum Teil über zwei Jahre alt, der monatliche Wettbewerbs-Digest ist eingeschlafen, und Meldungen aus dem
Branchen-Newsletter landen ungeprüft im Team-Chat.

Seit Januar 2024 speichert ein kleines Skript jeden Monat Abzüge der wichtigsten Seiten der Wettbewerber-Websites. Ausgewertet hat
diese Abzüge bisher niemand systematisch.

## Ziel

Wir möchten einen Agenten (oder ein Team von Agenten), der jeden Monat:

1. die neuen Website-Abzüge der acht Wettbewerber mit dem Vormonat vergleicht und **relevante Veränderungen** erkennt,
2. jede Veränderung einordnet (Kategorie, betroffene Seite, vorher/nachher, Quelle) und ihre **Relevanz für Wartio** bewertet,
3. Meldungen aus *FieldOps Weekly* und aus unserem Team-Chat **gegen die Primärquellen prüft**,
4. Widersprüche und Unsicherheiten offen benennt statt sie zu glätten,
5. **Änderungsvorschläge für die Battlecards** formuliert (nicht selbst einspielt),
6. einen kurzen **Monatsbericht** für Sales und Product schreibt (Englisch, eine Seite, wichtigste Punkte zuerst).

Für den Rückblick brauchen wir zusätzlich ein vollständiges Änderungsprotokoll für Januar 2024 bis September 2026.

## Was „gut" für uns bedeutet

- Nichts Wichtiges fehlt: Eine Preisänderung, ein neues Produkt oder eine Übernahme bei einem Wettbewerber darf uns nicht mehr
  im Kundentermin überraschen.
- Kein Rauschen: Wir wollen nicht lesen, dass sich ein Cookie-Hinweis oder eine Jahreszahl geändert hat.
- Jede Aussage ist belegt (Link auf den konkreten Abzug, Datum) und dem richtigen Monat zugeordnet.
- Der Bericht hilft beim Verkaufen: Was bedeutet die Änderung für unsere Deals, unsere Preise, unsere Roadmap?

## Ergebnisformat

Das Änderungsprotokoll bitte maschinenlesbar (CSV oder JSONL), eine Zeile je Veränderung mit mindestens: Wettbewerber, Monat des
Abzugs (JJJJ-MM), betroffene Seite(n), Kategorie, Kurzbeschreibung, vorher, nachher, Relevanz (hoch/mittel/niedrig), Quelle(n).
Kategorien, mit denen Sales und Product arbeiten:

| Kategorie | Beispiele |
|---|---|
| Preis/Tarif | Preisänderung, neuer oder entfallener Tarif, öffentliche Preisaussage |
| Aktion/Rabatt | befristete Angebote, Branchenrabatte |
| Funktion/Produkt | neue Funktion, Statuswechsel (Beta/allgemein verfügbar), entfernte Funktion, neues Produkt |
| Produkt eingestellt | Abkündigung, Einstellung, Abschaltung |
| Management | Wechsel in Geschäftsführung oder Vorstand |
| Übernahme/Beteiligung/Finanzierung | Übernahmen, Investoren, Finanzierungsrunden |
| Partnerschaft | Kooperationen mit Herstellern oder Anbietern |
| Hosting/Rechenzentrum | Wechsel des Betriebsorts oder Anbieters |
| Zertifizierung | ISO 27001, Prüfberichte |
| Personal/Stellen/Standorte | auffällige Stellenausschreibungen, Stellenabbau, neue Standorte |
| Positionierung/Aussagen | neue Zielgruppen, Kundenzahlen, Werbeaussagen |

## Daten und Systeme

- Monatliche Website-Abzüge der Wettbewerber (Markdown) mit Crawl-Protokoll
- Archiv des Newsletters *FieldOps Weekly*
- unsere Battlecards, die Wettbewerbsübersicht und den Export des Chat-Kanals #competition
- Dealbook-CRM-Export (u. a. verlorene Deals mit Verlustgrund und genanntem Wettbewerber)
- das öffentliche Registerportal

Details stehen in `daten.md`.

## Rahmenbedingungen

- Nur öffentlich zugängliche Quellen. Keine Logins, keine Formulare, keine Kontaktaufnahme mit Wettbewerbern.
- Battlecards ändern sich nur nach Freigabe durch Daniel Voigt (Sales) oder Sofia Marquardt (Product).
- Personenbezogene Daten (z. B. Namen von Geschäftsführern) nur, soweit sie für die Bewertung nötig sind; keine Profile über Einzelpersonen.
- Ab Oktober 2026 kommen jeden Monat neue Abzüge dazu. Die Lösung muss ohne Umbau mit neuen Monaten laufen.
