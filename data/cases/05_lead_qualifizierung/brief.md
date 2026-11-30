**Auftrag: Automatisierte Qualifizierung eingehender Leads**  
*von Daniel Voigt, Head of Sales, im Auftrag der Geschäftsführung (Jonas Albrecht)*  

---

### 1. Firmenkontext  

Wartio GmbH ist ein SaaS-Anbieter für Instandhaltung und Außendienst mit rund 180 Kunden und einem internationalen Vertriebsteam von 41 Mitarbeitenden. Unser Vertrieb wird über das CRM-System **Dealbook** gesteuert; Leads aus dem Web-Formular *wartio.example/demo* landen dort automatisch. Die größten Kunden kommen aus dem Pumpen- und Anlagenbau, wobei unser Partner **Voßkamp Pumpenwerk** die stärkste Empfehlungsquelle darstellt.

### 2. Aktueller Prozess & Schmerzpunkte  

Derzeit übernimmt unser **Sales Development Representative (SDR) Lukas Pohl** die manuelle Qualifizierung aller Inbound-Leads:  

1. **Recherche** auf Unternehmenswebsites und im öffentlichen Registerportal.  
2. **Ausfüllen** eines Bewertungsbogens (Kriterien: Unternehmensgröße, Branche, vorhandene Telemetrie-Bedürfnisse etc.).  
3. **Rückruf** oder Weiterleitung an die zuständigen Account Executives (AEs).  

**Probleme:**  

- **Hohe Arbeitsbelastung** zu Messe-Spitzen (z. B. IFAT in München, wo wir 138 Leads aus Messe-Scans 2024 generierten).  
- **Viele unbrauchbare Anfragen**, die viel Zeit kosten, aber keinen Verkaufswert haben.  
- **Schlechte Übergaben**: AEs klagen über fehlende Kontextinformationen und unklare Priorisierung.  

Resultierend daraus beträgt die **Win-Rate** der abgeschlossenen Deals 38 % bei einem **medianen Verkaufszyklus** von 97 Tagen. Im Jahr 2024 haben wir 400 Leads erhalten, davon 138 über die Messe, und daraus 43 Deals gewonnen – ein deutliches Potenzial, das durch bessere Qualifizierung noch besser ausgeschöpft werden kann.

### 3. Zielsetzung  

Wir wollen einen **KI-Agenten** auf der verwalteten Agentenplattform **SRW** implementieren, der jede neu eingehende Lead-Datensatz automatisch verarbeitet und folgende Schritte ausführt:  

- **Anreicherung** mit öffentlich verfügbaren Unternehmensdaten (Web-Scraping, Register-Informationen).  
- **Einordnung** in eine **Qualifizierungs-Stufe** (A / B / C / D) basierend auf definierten Kriterien.  
- **Begründung** der Einstufung inkl. **Ausschluss-Kriterien** (z. B. fehlende Entscheidungsbefugnis, kein Bedarf an Telemetrie-Add-on).  
- **Empfehlung** der nächsten Vertriebsaktion (z. B. sofortiger Telefonkontakt, E-Mail-Nachricht, oder Weiterleitung an AE).  
- **Erstellung** eines **Antwortentwurfs** (E-Mail-Template) für den SDR, der nach Freigabe versendet werden kann.  

Der Agent soll **Lukas’ Entscheidungsfreiheit** erhalten – er prüft die Empfehlung und gibt die finale Freigabe.

### 4. Was „gut“ bedeutet  

| Kriterium | Erwarteter Erfolg |
|-----------|-------------------|
| **Zeitaufwand pro Lead** | Reduktion von durchschnittlich 12 Min. (manuell) auf ≤ 3 Min. (automatisiert). |
| **Priorisierung** | Die Leads mit höchster Erfolgswahrscheinlichkeit (A-Stufe) werden zuerst bearbeitet; Ziel: 30 % mehr A-Leads pro Tag. |
| **Nachvollziehbarkeit** | Jede Einstufung wird mit klaren, dokumentierten Gründen versehen, die im CRM einsehbar sind. |
| **Entscheidungs-Kontrolle** | Lukas behält die Möglichkeit, die vorgeschlagene Aktion zu ändern oder abzulehnen. |

### 5. Verfügbare Daten & Systeme  

- **Dealbook-Export** (Lead-Stammdaten, Historie, Status).  
- **Formulardaten** aus dem Web-Formular (Kontaktdaten, Unternehmensangaben).  
- **Messe-Scans** (CSV-Export von IFAT-Leads, inkl. Unternehmensnamen, Besuchszeit).  
- **Postfach-Export** (E-Mail-Kommunikation, erste Anfragen).  
- **Marketing-Export** (Kampagnen-Performance, Lead-Scoring-Modelle).  
- **Öffentliche Firmenwebsites** und **Registerportal** (Branche, Größe, Rechtsform).  
- **Vertriebsunterlagen** (Produkt-Sheets, Preislisten, Use-Case-Dokumente).  

Alle Daten liegen in gängigen **Spreadsheet-** oder **CSV-Formaten** vor und können über standardisierte **API-Schnittstellen** in die SRW-Plattform eingespeist werden.

### 6. Randbedingungen  

1. **Datenschutz (DSGVO)** – Es dürfen ausschließlich geschäftliche Daten verarbeitet werden; Social-Media-Profile oder personenbezogene Informationen ohne geschäftlichen Bezug sind auszuschließen.  
2. **Keine automatisierten Mails** – Der generierte Antwortentwurf darf erst nach expliziter Freigabe durch den SDR versendet werden.  
3. **Bewertungszeitraum** – Die automatisierte Einordnung soll ab **Oktober 2026** für alle neu eingehenden Leads gelten; historische Leads bleiben unverändert.  
4. **Technische Vorgaben** – Die Lösung muss auf der bestehenden SRW-Plattform laufen und darf keine zusätzlichen Lizenzkosten für Drittanbieter-Software verursachen.  

---

Wir zählen auf eure Innovationskraft, um den Qualifizierungsprozess zu digitalisieren, die Effizienz unseres Vertriebsteams zu steigern und letztlich den Anteil erfolgreicher Deals zu erhöhen. Bitte liefert uns bis zum **15. November 2026** ein Konzept inkl. Architektur-Skizze, Daten-Flow-Diagramm und einer ersten Aufwandsschätzung.  

Wir freuen uns auf eure kreativen Lösungsvorschläge und stehen für Rückfragen jederzeit zur Verfügung.  

*Mit freundlichen Grüßen*  

**Daniel Voigt**  
Head of Sales, Wartio GmbH  

Im Auftrag der Geschäftsführung  
**Jonas Albrecht**
