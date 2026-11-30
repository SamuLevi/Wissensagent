# Interview: Remo Hahn

**Datum:** 15.09.2026  
**Teilnehmende:**  
- **LH** – Lena Hagedorn, Controlling, Projektteam Digitalisierung  
- **RH** – Remo Hahn, Sachbearbeiter Vertriebsinnendienst (seit 2018)  

**Thema:** Prozessaufnahme „Angebotserstellung aus Kundenanfragen“ bei der Voßkamp Pumpenwerk GmbH & Co. KG  

---  

### Interview  

**LH:** Guten Morgen, Remo. Danke, dass du dir Zeit für das Interview genommen hast. Wir wollen heute den aktuellen Ablauf der Angebotserstellung aus Kundenanfragen dokumentieren. Könntest du bitte den Prozess von Anfang bis Ende kurz skizzieren?  

**RH:** Klar, ich fange am besten mit dem Eingang der Anfrage an. Meistens kommt die Anfrage per E-Mail, manchmal über unser Kundenportal oder als PDF-Anhang in einem Ticket-System. Ich lege dann sofort ein neues **WAVE**-Ticket an – das ist unser zentrales CRM/ERP-Tool.  

```bash
# Beispiel-Logeintrag beim Anlegen eines Tickets
2026-09-15 08:12:03 INFO  TicketID=45321 Created by RH
2026-09-15 08:12:05 INFO  Customer=Gemeindewerke Birksen (Kundennr. 10234) 
2026-09-15 08:12:07 INFO  RequestType=Angebotsanfrage – Pumpen Typ-A
```

**LH:** Und was passiert danach?  

**RH:** Ich prüfe, ob die Kundennummer im System existiert. Wenn nicht, lege ich sie manuell an – das passiert leider öfter als man denkt, weil wir bei Neukunden nicht immer sofort alle Stammdaten erhalten. Sobald die Kundendaten stimmen, schaue ich, ob ein technisches Auslegungsdokument nötig ist.  

**LH:** Wie gehst du mit den Auslegungsregeln um?  

**RH:** Ich habe mir die Auslegungsregeln ausgedruckt und hänge sie an meinen Monitor. Für einfache Pumpen (z. B. **P-100**, **P-150**) lege ich die Auslegung selbst aus. Ich rechne die Fördermenge, den Druck und die NPSH-Anforderung durch und trage das Ergebnis in die **WAVE**-Angebotsmaske ein.  

```markdown
**Auslegungsbeispiel P-100**  
- Fördermenge: 3 m³/h  
- Druck: 2,5 bar  
- NPSH: 3,2 m  
```

**LH:** Und wenn die Anforderung komplexer ist?  

**RH:** Dann schicke ich die Anfrage an den technischen Vertrieb. Das ist leider die größte Engstelle: Der technische Vertrieb braucht oft ein bis drei Tage, um die Auslegung zu prüfen, weil sie parallel an mehreren Projekten arbeiten. In der Praxis dauert die Durchlaufzeit für das komplette Angebot dann **drei bis sechs Tage**, bei besonders komplexen Auslegungen sogar länger.  

**LH:** Wie erstellst du das eigentliche Angebot?  

**RH:** Ich kopiere meistens ein altes Angebot aus **WAVE** und passe die Mengen an. Dabei passiert es manchmal, dass der Preis aus dem alten Angebot stehen bleibt, obwohl wir bereits eine neue Preisliste haben. Das ist ein typischer Fehler, weil **WAVE** nicht automatisch die aktuelle Preisliste zieht, wenn man das Angebot dupliziert.  

```text
# Beispiel für ein fehlerhaftes Angebot
Angebot #A-2026-045
Produkt: P-150
Menge: 2 Stück
Preis laut alter Liste: 1.250,00 €
Preis laut neuer Liste (01.07.2026): 1.300,00 €
```

**LH:** Wie gehst du mit Ersatzteilen um?  

**RH:** Für Ersatzteile habe ich eine eigene Excel-Liste, in der ich alte Ersatzteilnummern nachschlage. Das ist nicht ideal, weil manche ET-Nummern doppelt vorkommen. Wenn ich ein Duplikat finde, rufe ich den Kunden an, um die korrekte Nummer zu bestätigen.  

```excel
| ET-Nummer | Beschreibung          | Preis  |
|-----------|-----------------------|--------|
| 00123     | Dichtung Typ A        | 12,50€ |
| 00123     | Dichtung Typ A (alt)  | 10,00€ |
| 00456     | Lager B               | 45,00€ |
```

**LH:** Gibt es besondere Fälle, die dir im Gedächtnis geblieben sind?  

**RH:** Ja, bei den **Gemeindewerken Birksen**. Wir haben dort zwei Kunden mit fast gleichem Namen, aber unterschiedlichen Kundennummern (10234 und 10235). Ich habe zweimal das Angebot an die falsche Kundennummer geschickt – das war peinlich, weil die falsche Rechnung dann an den falschen Kunden ging.  

```log
2026-09-13 14:22:11 WARN  Sending offer to CustomerID=10235 (should be 10234)
2026-09-14 09:05:33 INFO  Customer corrected receipt of offer
```

**LH:** Wie erkennst du gesperrte Kunden im System?  

**RH:** Gesperrte Kunden werden in **WAVE** nur sichtbar, wenn man den Reiter **Buchhaltung** öffnet. Im normalen Verkaufs-Reiter wird die Kundennummer ausgegraut, aber das ist nicht sofort ersichtlich, bis man dort wechselt.  

```bash
# Befehl zum Anzeigen gesperrter Kunden
wave --show --module Buchhaltung --filter status=gesperrt
```

**LH:** Wie dokumentierst du deine Arbeit im Tagesverlauf?  

**RH:** Ich nutze Markdown in den internen Tickets, weil das unser Team leicht lesen kann. Zum Beispiel schreibe ich bei jedem Angebot einen kurzen Abschnitt:  

```markdown
**Angebot #A-2026-078**  
- Kunde: Stadtwerke Nord (Kundennr. 11002)  
- Produkt: P-200, Menge 1  
- Preis: 1.800,00 € (nach neuer Preisliste)  
- Hinweis: Ersatzteil-Nummer 00456 bestätigt per Telefon
```

**LH:** Gibt es noch weitere Stolpersteine, die du im Prozess siehst?  

**RH:** Ein weiteres Problem ist, dass wir bei der Preisprüfung oft manuell nachschauen müssen, weil **WAVE** keine automatische Preiskontrolle beim Kopieren von Angeboten hat. Außerdem gibt es keine zentrale Historie für ausgedruckte Auslegungsregeln – ich habe meine eigene kleine Sammlung, aber das ist nicht standardisiert.  

**LH:** Wie gehst du mit Rückfragen von Kunden nach dem Versand des Angebots um?  

**RH:** Die Kunden rufen meistens an, wenn sie Unstimmigkeiten im Preis oder in den Mengen entdecken. Dann öffne ich das Ticket wieder, prüfe das Angebot im System und korrigiere es, falls nötig. Jede Korrektur wird im Ticket-Verlauf mit einem Kommentar versehen, damit wir später nachvollziehen können, was geändert wurde.  

```markdown
> **Kommentar (RH, 2026-09-16 10:45):**  
> Preis für P-150 auf neue Preisliste (1.300,00 €) angepasst. Kunde informiert per Mail.
```

**LH:** Vielen Dank, Remo. Das war sehr aufschlussreich und gibt uns einen guten Überblick über den Ist-Zustand.  

**RH:** Gern geschehen. Wenn du noch weitere Details brauchst, sag Bescheid.
