# Brief – Support-Triage (Fall 03)  
**Datum:** 2026-09-21  

## Auftraggeber
- **Jonas Albrecht** – CEO, Wartio GmbH  
- **Hannah Brückner** – Lead Support, Wartio GmbH  

## Unternehmens- und Kunden-Kontext
- **Wartio GmbH** (Leipzig) – 41 Mitarbeitende, SaaS-Plattform für Instandhaltung und Außendienst, Telemetrie-Add-on *Wartio Connect*.  
- **Kundenbasis:** ca. 183 Kunden (Stadtwerke, Wasserverbände, Anlagen- und Maschinenbauer, Gebäudetechnik etc.).  
- **Größter Kunde:** Voßkamp Pumpenwerk – ca. 30 aktive Nutzer im Service-Umfeld.  
- **Kommunikationssprache:** Internes Team arbeitet auf Englisch; Kundenanfragen werden überwiegend auf Deutsch gestellt.  

## Aktueller Support-Prozess
1. **Eingangskanäle**  
   - Öffentlicher Support-Tracker (Gitea) – <https://support.wartio.example> (Repository `wartio/support`).  
   - E-Mail-Postfach `support@wartio.example`.  

2. **Manuelle Verarbeitung**  
   - E-Mails werden von Hand in den Tracker importiert.  
   - Hannah Brückner und ein kleines Support-Team sichten jedes neue Issue:  
     - Zuordnung zu einer **Kategorie** (z. B. Störung, Feature-Frage, Dokumentations-Anfrage).  
     - **Priorität** bestimmen (P1 – P4).  
     - Fehlende Pflichtangaben (Mandant, Version, Gerät, Schritte) nachfragen.  
     - Dubletten erkennen und schließen.  
     - Verweis auf passende Dokumentation.  
     - Weiterleitung an Entwicklung oder Produkt-Team, falls nötig.  

## Schmerzpunkte
| Problem | Auswirkungen |
|---------|--------------|
| Unvollständige Meldungen (fehlende Angaben) | Hoher Rückfrage-Aufwand, Verzögerungen |
| Viele Dubletten (identische Störungen/Fragen) | Redundante Arbeit, verwirrende Ticket-Übersicht |
| Fragen, die bereits in der Doku beantwortet sind | Zeitverlust, verärgerte Kunden |
| Uneinheitliche Labels & Prioritäten | Inkonsistente Bearbeitung, Fehlpriorisierung |
| Personalknappheit (eine Stelle seit 2025 nicht nachbesetzt) | Hoher Zeitdruck, Risiko von Übersehenen |

## Zielsetzung des KI-Agents
Entwicklung eines **Assistenz-Agents**, der **vor der manuellen Sichtung** die eingehenden Issues (sowohl Tracker-Einträge als auch aus dem Mail-Export) analysiert und für das Support-Team vorbereitete Vorschläge liefert.

### Erwartete Funktionen
1. **Kategorisierung** – automatisierte Zuordnung zu einer vordefinierten Support-Kategorie.  
2. **Vollständigkeits-Check** – Erkennen fehlender Pflichtangaben (Mandant, Version, Gerät, Reproduktionsschritte) und Auflistung der benötigten Informationen.  
3. **Dublettenerkennung** – Suche nach bereits bestehenden Issues mit ähnlichem Inhalt, inkl. Link-Verweis.  
4. **Dokumentations-Zuordnung** – Vorschlag der relevantesten Doku-Seite (inkl. historischer Versionen).  
5. **Prioritäts-Empfehlung** – basierend auf Inhalt, Kunden-Typ und Dringlichkeit.  
6. **Nächster-Schritt-Empfehlung** – z. B. Rückfrage an Kunden, Weiterleitung an Entwicklung, sofortige Lösung aus Doku.  
7. **Antwortentwurf** – automatisch generierter Text in der Sprache des Kunden (Deutsch oder Englisch), der die fehlenden Angaben anfordert oder direkt eine Lösung vorschlägt.  

### Qualitätskriterien aus Sicht des Supports
- **Treffsicherheit** der vorgeschlagenen Kategorie, Priorität und Dokumentation.  
- **Reduktion** der durchschnittlichen Bearbeitungszeit pro Issue um mindestens **30 %**.  
- **Keine** sicherheitsrelevanten oder kritischen Störungen werden übersehen.  
- **Kundenzufriedenheit**: Antworten entsprechen dem aktuellen Stand der Dokumentation und vermeiden unnötige Rückfragen.  

## Daten & Zugang
| Quelle | Beschreibung | Hinweis |
|--------|--------------|---------|
| Export des Trackers | Issues, Kommentare, Labels, Nutzer, Meilensteine (CSV/JSON) | Öffentlich, keine personenbezogenen Daten |
| Öffentliche Doku | `docs.wartio.example` inkl. archivierter Versionen | Lizenzfrei, für Referenz |
| Support-Mail-Export | Vollständiger Postfach-Dump (`support@wartio.example`) | Anonymisiert, DSGVO-konform |
| Internes Handbuch | Prozesse, Produkt-Infos, Customer-Success-Richtlinien | Nur innerhalb der bereitgestellten Umgebung nutzbar |

### Datenschutz & Compliance
- **Keine** Weitergabe von personenbezogenen Daten oder Zugangsdaten.  
- Verarbeitung ausschließlich innerhalb der vom Kurs bereitgestellten Umgebung.  
- **Kein** automatisches Posten, Schließen oder Weiterleiten ohne explizite menschliche Freigabe im ersten Schritt.  

## Rahmenbedingungen für die Umsetzung
1. **Kontinuierliche Datenbasis** – Während des Semesters fließen fortlaufend neue Issues und Mails ein; das Modell muss robust gegenüber Updates sein.  
2. **Keine Änderung am Live-Tracker** – Der Agent arbeitet ausschließlich auf Export-Daten; Änderungen am Produktions-Tracker dürfen erst nach menschlicher Bestätigung übernommen werden.  
3. **Integration** – Der Agent liefert seine Vorschläge als strukturierte Ausgabe (z. B. JSON) für den manuellen Import in den Tracker.  
4. **Sprachunterstützung** – Erkennung der Eingabesprache (Deutsch/Englisch) und Generierung der Antwort in derselben Sprache.  
5. **Versionierung** – Dokumentations-Vorschläge berücksichtigen die zum Zeitpunkt der Meldung gültige Version des Produkts.  

## Erwartete Ergebnisse (nach Projektabschluss)
- **Reduzierte Rückfragen:** Mindestens 40 % weniger Nachfragen zu fehlenden Angaben.  
- **Schnellere Erstbearbeitung:** Durchschnittliche Zeit von Issue-Eröffnung bis erster Support-Antwort reduziert um mindestens ein Arbeitstag.  
- **Verbesserte Dublettenerkennung:** 80 % der doppelten Meldungen werden automatisch erkannt und verlinkt.  
- **Konsistente Labels & Prioritäten:** Einheitliche Klassifikation über 95 % der Fälle.  
- **Positive Rückmeldung** des Support-Teams (Hannah Brückner) hinsichtlich Entlastung und Genauigkeit.  

---  

*Dieses Dokument dient als Grundlage für die Analyse und Konzeption eines KI-gestützten Support-Triages im Rahmen des Hochschulprojekts. Alle Angaben beziehen sich auf das fiktive Unternehmen Wartio GmbH und sind ausschließlich für den Studienzweck zu verwenden.*
