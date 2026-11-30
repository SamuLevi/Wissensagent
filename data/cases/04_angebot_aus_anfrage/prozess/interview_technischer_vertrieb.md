# Interview: Helene Weinhage

**Datum:** 18.09.2026  
**Teilnehmende:**  
- **Lena Hagedorn (LH)** – Controlling, Projektteam Digitalisierung  
- **Helene Weinhage (HW)** – Anwendungstechnikerin Technischer Vertrieb, Voßkamp Pumpenwerk GmbH & Co. KG (seit 2008)  

**Thema:** Prozessaufnahme „Angebotserstellung aus Kundenanfragen“  

---  

**LH:** Guten Morgen, Helene. Danke, dass du dir Zeit für das Interview genommen hast. Wir wollen den aktuellen Ablauf der Angebotserstellung aus Kundenanfragen detailliert dokumentieren. Bitte beschreibe zunächst, wie du die Anfragen typischerweise erhältst.  

**HW:** Guten Morgen, Lena. Die meisten Anfragen kommen per E-Mail an die zentrale Vertriebsadresse **vertrieb@vosskamp-pumpen.example**. Die Betreffzeile enthält meist die Kundennummer und das Stichwort „Auslegung“. Im Anhang befindet sich häufig ein Excel-Sheet mit den Prozessdaten: Förderstrom (m³/h), Förderhöhe (m), Fluidtyp, zulässige Maximaldruck (bar) und ggf. Temperaturbereich (°C). Bei Trinkwasserprojekten wird zusätzlich das Prüf- bzw. Zulassungs-Zertifikat (z. B. VDA-Norm) verlangt.  

**LH:** Wie sieht dein erstes Vorgehen nach Eingang der Mail aus?  

**HW:** Zuerst prüfe ich, ob alle notwendigen Parameter vorhanden sind. Fehlende Angaben (z. B. genaue Förderhöhe) fordere ich sofort per Rückfrage an. Dann ordne ich die Anfrage einer der drei Auslegungskategorien zu:  

1. **Standardpumpen-Auslegung** – hier greife ich auf die **VOSS-Select**-Regelwerk (Version 2.1, Oktober 2024) zurück.  
2. **Sonderauslegung** – wenn das Fluid nicht in den Standard-Werkstoffklassen (z. B. 1.4404 für Trinkwasser) liegt oder die Förderbedingungen außerhalb der definierten Grenzen liegen.  
3. **Ersatz-/Retrofit-Auslegung** – bei Nachrüstung von Bestandsanlagen, insbesondere bei VOSS-Control 2.  

**LH:** Kannst du die Entscheidungslogik der VOSS-Select-Regeln kurz zusammenfassen?  

**HW:** Ja. Die Regeln besagen, dass der Innendienst die kleinste Motorleistung auswählen muss, deren **Nennpunkt-Förderstrom** und **Nennpunkt-Förderhöhe** die Kundenanforderungen erfüllen. Konkret bedeutet das:  

- **Motorleistung** wird in kW angegeben; die Auswahl beginnt bei 0,75 kW und steigt in Stufen von 0,5 kW.  
- **Förderstrom** wird in m³/h gemessen; die Pumpenfamilie liefert Werte von 5 m³/h bis 250 m³/h in 5-m³-Schritten.  
- **Förderhöhe** wird in m angegeben; die zulässige Hubhöhe reicht von 10 m bis 120 m in 5-m-Schritten.  

Die Regel fordert, dass **keine überdimensionierte Pumpe** gewählt wird, weil das zu höheren Investitionskosten und zu einem ineffizienten Betrieb führt.  

**LH:** Wie läuft das in der Praxis ab?  

**HW:** In der Praxis sieht das so aus: Ich öffne das **VOSS-Select-Tool** (Excel-basiert, Makro-unterstützt). Ich trage die Kundenparameter ein, das Tool berechnet automatisch die kleinste Motorleistung, die die Bedingungen erfüllt, und schlägt die zugehörige Pumpen- und Motorkombination vor. Anschließend prüfe ich, ob das vorgeschlagene Pumpen-Modell die **Werkstoffanforderungen** erfüllt.  

**LH:** Du hast erwähnt, dass der Außendienst häufig zu groß auslegt. Wie wirkt sich das aus?  

**HW:** Der Außendienst, der meist vor Ort beim Kunden ist, neigt dazu, eine Pumpe mit einer höheren Motorleistung zu empfehlen, um „auf Nummer sicher“ zu gehen. Das führt zu folgenden Problemen:  

- **Kostenerhöhung**: Die Anschaffungskosten steigen proportional zur Motorleistung (ca. + 15 % pro zusätzlichem 0,5 kW).  
- **Energieineffizienz**: Die spezifische Energieverbrauchskennzahl (kWh/(m³·m)) verschlechtert sich, weil die Pumpe bei Teillast arbeitet.  
- **Keine zusätzliche Sicherheit**: Der Sicherheitsfaktor wird nicht erhöht, weil die Pumpen bereits nach DIN 2458 ausgelegt sind.  

Der Kunde zahlt also mehr, ohne dass die Betriebssicherheit messbar steigt.  

**LH:** Wie gehst du mit Trinkwasser-Anforderungen um?  

**HW:** Für Trinkwasser-Anwendungen gibt es zwei zulässige Werkstoffklassen:  

1. **VM** (VOSS-Material) in **1.4404** (Edelstahl AISI 316L) – ausschließlich für reine Trinkwasser-Installationen.  
2. **Druckerhöhungsanlagen** nach **VDA-Norm** – dort ist ebenfalls 1.4404 vorgeschrieben.  

Bei **VN** (Versorgungsnetz) gibt es keine Trinkwasser-Zulassung, weil dort andere Normen (z. B. **DIN 1988**) gelten. Wenn ein Kunde ein Trinkwasser-Projekt meldet, prüfe ich zwingend, ob das angefragte Pumpen-Modell in 1.4404 verfügbar ist. Falls nicht, muss ich das Projekt ablehnen oder ein Sondermaterial anfragen.  

**LH:** Wie sieht es bei der Nachrüstung von VOSS-Control-Systemen aus?  

**HW:** Wenn ein Kunde eine alte **VOSS-Control 2** (Seriennummern bis 2015) ersetzen will, ist die **Niveausonde** zwingend mit dem neuen **VC3-SENS-HY** auszutauschen. Das ist in der internen Vorgabe verankert, weil die alte Sonde nicht mehr die erforderliche Messgenauigkeit (± 0,2 m) liefert und nicht mit den neuen Kommunikationsprotokollen (PROFIBUS DP, EtherNet/IP) kompatibel ist. In der Praxis wird das jedoch häufig übersehen: Der Innendienst legt das neue Steuergerät an, vergisst aber die Sonde, weil sie im Bestellformular nicht explizit aufgeführt ist. Das führt zu Nachträgen und Verzögerungen.  

**LH:** Wie oft kommt es zu solchen Vergesslichkeiten?  

**HW:** Schätzungsweise **30 %** der Ersatz-Aufträge für VOSS-Control 2 enden mit einer nachträglichen Ergänzungsbestellung für die Niveausonde.  

**LH:** Könntest du den gesamten Zeitablauf von Eingang der Mail bis zum Versand des Angebots skizzieren?  

**HW:** Gern. Der Ablauf lässt sich in fünf Hauptschritte unterteilen:  

1. **Eingang & Vorprüfung (0–1 Tag)**  
   - Mail öffnen, Anhang speichern, Vollständigkeit prüfen.  
   - Fehlende Daten per Rückfrage anfordern (typischerweise 1 Tag).  

2. **Auslegung (1–3 Tage)**  
   - VOSS-Select-Tool starten, Parameter eintragen.  
   - Werkstoff- und Norm-Prüfung (z. B. 1.4404, VDA).  
   - Bei Sonderauslegung ggf. Rücksprache mit Konstruktion (bis zu 2 Tage).  

3. **Kalkulation (2–4 Tage)**  
   - Stücklisten aus ERP (ERP MM) generieren.  
   - Preisermittlung inkl. Zuschläge (Transport, Zertifizierung).  
   - Genehmigung durch den Leiter Vertrieb (max. 1 Tag).  

4. **Erstellung des Angebotsdokuments (4–5 Tage)**  
   - Angebotstext in Word-Template einfügen, technische Datenblätter anhängen.  
   - Prüfen, ob die Niveausonde bei VOSS-Control-Austausch berücksichtigt ist.  

5. **Versand & Nachverfolgung (5–7 Tage)**  
   - Angebot per E-Mail an den Kunden senden, Kopie an den Außendienst.  
   - Follow-Up-Reminder im CRM (Dynamics 365) setzen (nach 3 Tagen).  

Der **Rückstau** im Posteingang beträgt aktuell **eine Woche**, weil das Volumen an Anfragen im letzten Quartal um **25 %** gestiegen ist (von 120 auf 150 Anfragen pro Monat).  

**LH:** Wie bewertest du die Kennzahl „2 Tage Durchlaufzeit“?  

**HW:** Ich halte das für **Wunschdenken**. Selbst unter idealen Bedingungen (alle Daten vorhanden, keine Sonderauslegung) benötigen wir mindestens **5 Tage**, weil die einzelnen Schritte sequenziell ablaufen und interne Freigaben Zeit beanspruchen. Der aktuelle Mittelwert liegt bei **6,8 Tagen**.  

**LH:** Gibt es Engpässe, die den Durchlauf verlängern?  

**HW:** Ja, mehrere:  

- **Mail-Rückstau**: Die erste Vorprüfung verzögert sich, weil das Postfach täglich mehr als 200 ungelesene Anfragen enthält.  
- **Werkstoff-Verfügbarkeit**: 1.4404-Material hat aktuell eine Lieferzeit von **14 Tagen**, was in der Kalkulation berücksichtigt werden muss.  
- **Niveausonde-Bestand**: Der Lagerbestand ist nur zu **40 %** des Bedarfs, weil die alte Sonde seit 2022 nicht mehr produziert wird.  
- **Auslegungs-Tool-Performance**: Das Excel-Makro muss bei komplexen Sonderauslegungen bis zu **3 Minuten** pro Durchlauf rechnen, was bei hohem Aufkommen zu Wartezeiten führt.  

**LH:** Wie gehst du mit den Rückfragen an den Kunden um?  

**HW:** Ich nutze das **CRM-System** (Dynamics 365) für die Kommunikation. Jede Rückfrage wird als Aktivität mit Priorität „Hoch“ markiert und hat eine Frist von **2 Tagen**. Wenn der Kunde nicht innerhalb dieser Frist reagiert, setze ich automatisch ein Reminder-E-Mail. Trotzdem entsteht häufig ein zusätzlicher Tag Verzögerung, weil die Kunden oft erst nach Rücksprache mit ihrer eigenen Technikabteilung antworten.  

**LH:** Wie wird die Qualität der erstellten Angebote sichergestellt?  

**HW:** Nach Abschluss des Angebots prüft ein **Qualitäts-Reviewer** aus der Technik (meist ein Konstrukteur) das Dokument. Er kontrolliert:  

- Übereinstimmung mit VOSS-Select-Ergebnis.  
- Korrekte Werkstoffangabe (1.4404 vs. 1.4301).  
- Vollständigkeit der Anhänge (Datenblatt, Zertifikate, CE-Konformitätserklärung).  
- Hinweis auf Niveausonde bei VOSS-Control-Austausch.  

Der Reviewer hat **maximal 1 Tag** für die Freigabe.  

**LH:** Gibt es statistische Kennzahlen, die du regelmäßig auswertest?  

**HW:** Ja, wir erfassen monatlich:  

- **Durchschnittliche Durchlaufzeit** (6,8 Tage).  
- **Anteil der Standardauslegungen** (ca. 55 %).  
- **Fehlerrate bei fehlender Niveausonde** (30 % der Control-Austausch-Angebote).  
- **Kostenüberschreitung** bei Projekten, bei denen der Außendienst überdimensioniert hat (Durchschnitt + 12 % gegenüber VOSS-Select-Preis).  

**LH:** Wie würdest du den Einfluss des Außendienstes auf den Prozess beschreiben?  

**HW:** Der Außendienst liefert die ersten Kundenkontakte und oft eine **vorläufige Pumpenwahl**, die jedoch häufig zu groß dimensioniert ist. Diese Vorabauswahl wird im System als „Kunden-Vorschlag“ gespeichert und muss von mir im Auslegungsschritt überprüft und ggf. korrigiert werden. Der Außendienst hat keinen direkten Zugriff auf das VOSS-Select-Tool, deshalb entsteht ein **Doppelarbeitspotenzial**.  

**LH:** Welche Normen und Standards sind für die Angebotserstellung besonders relevant?  

**HW:** - **DIN 2458** – Pumpen-Auslegung und -Berechnung.  
- **VOSS-Select Version 2.1** – interne Auslegungsrichtlinie (Oktober 2024).  
- **VDA-Norm** für Trinkwasser-Druckerhöhungsanlagen.  
- **EN  ISO 9001:2015** – Qualitätsmanagement, insbesondere Abschnitt 8.5 (Produktrealisierung).  
- **EN  ISO 14001** – Umweltaspekte bei Materialwahl (z. B. Edelstahl-Recycling).  

**LH:** Abschließend, gibt es noch Punkte, die du für wichtig hältst, die wir bisher nicht angesprochen haben?  

**HW:** Ein Punkt, der immer wieder auftaucht, ist die **Dokumentationslücke** zwischen Außendienst und Innendienst. Der Außendienst liefert oft nur ein Freitext-Protokoll, das keine eindeutigen Parameter (z. B. genaue Förderhöhe) enthält. Dadurch entsteht ein Rückfragezyklus, der die Durchlaufzeit weiter erhöht. Außerdem fehlt im aktuellen Prozess ein **automatischer Abgleich** der Lagerbestände (z. B. Niveausonden) mit den Angebotsanforderungen, sodass wir erst beim Lieferanten-Check feststellen, dass ein Artikel nicht vorrätig ist.  

---  

*Ende des Interviews.*
