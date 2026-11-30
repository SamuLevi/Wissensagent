# Interview: Nadine Wöstmann

**Interview**  
**Datum:** 15.09.2026  
**Teilnehmende:**  
- **LH** – Lena Hagedorn, Projektteam Digitalisierung  
- **NW** – Nadine Wöstmann, Teamleiterin Service-Hotline (seit 2014)  

**Thema:** Prozessaufnahme „Störungsdiagnose“ bei Voßkamp  

---  

**LH:** Guten Morgen, Frau Wöstmann. Danke, dass Sie sich Zeit für das Interview genommen haben. Wir wollen den aktuellen Ablauf der Störungsdiagnose in Ihrer Service-Hotline möglichst exakt dokumentieren. Können Sie bitte den Prozess von der Meldung bis zur ersten Lösungsschritt beschreiben?  

**NW:** Guten Morgen. Ich fange am besten mit dem Service-Handbuch an, dort ist der Ablauf in fünf Hauptschritten definiert:  

1. **Eingang der Meldung** – Jede Kundenmeldung, egal ob Telefon, E-Mail oder Web-Formular, wird sofort in die zentrale **Eingangsliste** eingetragen. Die Liste ist ein Excel-File, das wöchentlich archiviert wird und per SharePoint freigegeben ist.  

2. **Anlage im System Wartio** – Der nächste Schritt ist die manuelle Anlage eines **Wartio-Auftrags**. Wir wählen in Wartio die Maske *„Neuer Störungsfall“*, geben das Meldedatum, die Kundennummer (falls vorhanden) und das betroffene Produkt ein.  

3. **Automatisierte Connect-Alarm-Zuordnung** – Bei Anlagen, die über das **Connect-Alarm-Modul** (Version 3.2, RFC 5424 konform) eine Fehlermeldung senden, wird der Alarm **automatisch** als Auftrag in Wartio angelegt. Das bedeutet, die Hotline muss hier nicht eingreifen; das System erzeugt den Datensatz, versieht ihn mit einer eindeutigen Auftrags-ID (z. B. *WRT-20260915-0012*) und verknüpft ihn mit dem zugehörigen Gerät.  

4. **Erstdiagnose** – Der Hotline-Mitarbeiter prüft die vom Kunden erhaltenen Angaben und führt die standardisierte Erstdiagnose durch (siehe Anhang A im Handbuch). Die wichtigsten Prüfschritte sind:  
   - **SIM-Karte** – Sichtprüfung, Sitzprüfung, ggf. Neu-Einsetzen.  
   - **Netzstatus** – Abfrage des Signal-Levels (RSSI) über das Diagnose-Tool *NetCheck* (Version 1.7).  
   - **Stromversorgung** – Messung der Eingangsspannung (Soll: 24 V ± 10 %).  

5. **Ergebnisdokumentation** – Das Ergebnis wird in das Feld *„Erste Lösung“* des Wartio-Auftrags geschrieben. Wenn das Problem behoben ist, schließen wir den Auftrag mit dem Status *„Gelöst“*; sonst wird er an die Fachabteilung weitergeleitet.  

**LH:** Wie hoch ist die Quote, dass Sie das Problem bereits beim ersten Anruf lösen können?  

**NW:** Nach den aktuellen Statistiken aus Wartio (Stand Juli 2026) liegt die **Erstlösungsquote** bei **über 85 %**. Das ist ein Ergebnis aus den letzten zwölf Monaten, wobei die Quote bei einfachen Verbindungsproblemen (z. B. SIM-Fehler) sogar bei 92 % liegt.  

**LH:** Wie gehen Sie mit Kunden um, die keine Seriennummer angeben können?  

**NW:** Das ist ein häufiger Fall. In etwa 70 % der Anrufe nennen Kunden weder die Seriennummer noch die genaue Modellbezeichnung. Wir suchen dann nach alternativen Identifikatoren:  

- **Ort** – Postleitzahl, Straßenname, ggf. Gebäudename.  
- **Alte Kundennummer** – Oft noch in den Altdatenbanken (z. B. *KUND-ALT-12345*).  

Die Suche in Wartio erfolgt dann über das Feld *„Standort“* oder *„Altkundennr.“*. Das Problem ist, dass die **Wartio-Suche** bei solchen Parametern sehr langsam ist – ein Suchlauf dauert durchschnittlich 12 Sekunden, bei hoher Last bis zu 45 Sekunden. Das führt zu Wartezeiten im Telefonat, weil wir die Ergebnisse erst abwarten können.  

**LH:** Können Sie ein typisches Beispiel für eine häufige Störung geben?  

**NW:** Ja. Der häufigste Grund für die Meldung *„keine Verbindung“* ist ein **SIM-Karten-Problem**. In 68 % der Fälle, in denen wir *„keine Verbindung“* diagnostizieren, liegt die Ursache tatsächlich an einer fehlerhaften SIM. Der Ablauf ist dann:  

1. Wir bitten den Kunden, die SIM-Karte herauszunehmen.  
2. Sichtprüfung auf Beschädigungen (Kratzer, Verbrennungen).  
3. Reinigen der Kontakte mit einem fusselfreien Tuch.  
4. Wieder einsetzen und das Gerät neu starten.  

Nach diesem Schritt melden 91 % der Kunden wieder eine stabile Verbindung.  

**LH:** Wie ist die Dokumentation Ihrer Anleitungen organisiert?  

**NW:** Die Hotline führt einen **Ordner mit ausgedruckten Anleitungen**. Diese Anleitungen stammen aus dem Service-Handbuch, Revisionen **1.0 bis 3.5**. Der Ordner liegt am Telefonarbeitsplatz, die einzelnen Blätter sind nach Produktgruppe sortiert (z. B. *„Rückstausensoren – Rev 2.3“*). Wir wissen jedoch nicht exakt, welche Revision gerade im Einsatz ist, weil die Blätter nicht eindeutig gekennzeichnet sind.  

**LH:** Wie werden die Service-Informationen (SIs) aktuell gepflegt?  

**NW:** Die **Übersichtsliste der Service-Informationen** wird von einer Kollegin aus der Fachabteilung gepflegt – seit dem Frühjahr 2026 hat sie jedoch keine Aktualisierungen mehr vorgenommen. Das bedeutet, dass neue technische Daten, zum Beispiel die geänderten **EMC-Grenzwerte** (nach IEC 61000-4-3) oder neue **Firmware-Versionen** (z. B. *FW v2.9.1*), nicht in der Liste auftauchen.  

**LH:** Wie wirkt sich das auf die Arbeit der Techniker aus?  

**NW:** Die Techniker ziehen in der Regel **keine Service-Informationen** aus dem Handbuch, weil sie die Übersichtsliste als veraltet ansehen. Stattdessen nutzen sie ihr eigenes Erfahrungswissen und die **Fehlermeldungen** aus dem Connect-Alarm-System. Das führt dazu, dass bei komplexen Störungen, bei denen mehrere Bauteile betroffen sein könnten, die Techniker nicht immer die optimalen Ersatzteile mitnehmen.  

**LH:** Gibt es konkrete Wünsche, wie der Prozess verbessert werden könnte?  

**NW:** Ja, wir haben mehrere Anforderungen, die wir als dringend ansehen:  

- **Vorschlag für Ursache und Bauteil** – Wenn das System bei einem Connect-Alarm automatisch eine **Ursache-Empfehlung** (z. B. *„SIM-Kontaktverschmutzung“*) und das passende **Ersatzteil** (z. B. *„SIM-Holder-Typ A“*) vorschlagen könnte, würden Techniker nicht zweimal anreisen.  

- **Optimierung der Wartio-Suche** – Eine Indexierung nach **Ort** und **Altkundennr.** wäre nötig, um die durchschnittliche Suchzeit von 12 s auf unter 3 s zu senken.  

- **Aktualisierung der Service-Informationen** – Eine verantwortliche Person, die die SI-Liste mindestens monatlich prüft und neue Normen (z. B. **EN 50121-1** für EMV) einpflegt.  

- **Spitzenbelastung nach Starkregen** – In den letzten drei Jahren haben wir nach starken Regenfällen (z. B. 30 mm/Std.) einen Anstieg von **Störungsfällen mit Wasserschäden** um ca. 15 % beobachtet. Eine präventive Checkliste für **Feuchtigkeitssensoren** wäre hier hilfreich.  

**LH:** Sie haben das Stichwort *„Spitzen nach Starkregen“* erwähnt. Können Sie das genauer erläutern?  

**NW:** Nach jedem Starkregenereignis (definiert als ≥ 25 mm Niederschlag innerhalb von 2 h, gemäß DWD-Warnstufe 3) erhalten wir vermehrt Meldungen zu **Korrosions- oder Kurzschluss-Fehlern** an den Feldgeräten. Die betroffenen Komponenten sind meist die **Eingangsstecker** und die **Gehäuseabdichtungen**. Die Techniker berichten, dass sie häufig erst beim Vor-Ort-Check feststellen, dass das Gehäuse undicht ist. Wenn wir im Vorfeld eine **Ursache-Empfehlung** erhalten würden („Mögliche Feuchtigkeit → Austausch Dichtung Typ B“), könnten wir die Ersatzteile bereits im ersten Anfahrtsplan berücksichtigen.  

**LH:** Wie gehen Sie aktuell mit der Dokumentation von solchen wetterbedingten Störungen um?  

**NW:** Derzeit wird jede Meldung manuell in das Feld *„Bemerkungen“* des Wartio-Auftrags eingetragen. Wir nutzen dort das Stichwort **„Wetter“** und ergänzen das Datum des Regenereignisses. Es gibt jedoch keine automatisierte Auswertung, sodass wir erst im Jahresabschluss die Häufigkeit per manueller Auswertung in Excel ermitteln.  

**LH:** Gibt es noch weitere Punkte, die Sie für die Prozessaufnahme als wichtig erachten?  

**NW:** Ein paar zusätzliche Details:  

- **Normen** – Alle Messungen (z. B. Spannung, RSSI) erfolgen nach den Vorgaben der **DIN EN 60601-1-2** (EMV-Grenzwerte) und **IEC 61850** (Kommunikationsprotokoll).  

- **Einheiten** – Wir dokumentieren Spannung in **Volt (V)**, Strom in **Ampere (A)**, Signalstärke in **dBm**, und die Temperatur in **°C**.  

- **Zeiten** – Die durchschnittliche **Bearbeitungszeit** pro Störungsfall beträgt 7 Minuten (inkl. Dateneingabe, Erstdiagnose, Dokumentation).  

- **Auftragsstatus** – Wartio unterscheidet die Stati *„Eingang“*, *„In Bearbeitung“*, *„Weitergeleitet“* und *„Gelöst“*. Bei Weiterleitung an einen Techniker wird automatisch ein **Einsatzplan-Eintrag** erzeugt, der im internen Kalender (E-Mail-Programm-Integration) erscheint.  

**LH:** Vielen Dank für die detaillierten Angaben, Frau Wöstmann. Das gibt uns eine sehr klare Basis für die weitere Analyse.  

**NW:** Gern geschehen. Ich stehe für Rückfragen jederzeit zur Verfügung.
