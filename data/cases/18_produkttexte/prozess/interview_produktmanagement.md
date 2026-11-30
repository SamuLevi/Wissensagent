# Interview: Heiner Buchholz

**Datum:** 23.09.2026  
**Teilnehmende:**  
- **LH** – Lena Hagedorn, Controlling, Projektteam Digitalisierung  
- **HB** – Heiner Buchholz, Anwendungstechniker Technischer Vertrieb (seit 1998), faktischer Produktverantwortlicher für Tauchmotorpumpen und Pumpstationen  

**Thema:** Produkttexte Webshop und Partner-Feeds  

---  

**LH:** Guten Morgen, Herr Buchholz. Danke, dass Sie sich heute Zeit nehmen. Wir wollen im Rahmen der Prozessaufnahme verstehen, wie die Produkttexte für den Webshop und die Partner-Feeds aktuell entstehen und wer dabei welche Verantwortung trägt.  

**HB:** Guten Morgen, Frau Hagedorn. Ja, gern. Ich fange am besten mit einer groben Übersicht an, dann kann ich im Detail auf die einzelnen Punkte eingehen.  

1. **Wie die Texte zu mir kommen** – In der Praxis bekomme ich Texte nur, *wenn jemand dran denkt*, das heißt, wenn ein Kollege aus dem Vertrieb, aus dem Marketing oder aus der Produktentwicklung gerade ein neues Datenblatt braucht oder eine Aktualisierung plant. Das passiert selten, und meistens sind das rein deutschsprachige Texte. Ich habe bislang *keinen* Feed gesehen, also keine automatisierten Datenlieferungen, die wir prüfen könnten.  

2. **Worin die Basis liegt** – Für mich ist das System **WAVE** die „Wahrheit“ für alle technischen Daten. Dort stehen die Stücklisten, die Kennzahlen, die Werkstoffangaben – also die Fakten, die wir intern nutzen. Die Bezeichnungen im ERP-System dagegen sind teilweise *uralt*. Ein gutes Beispiel: Das Bauteil „Schneidrad“ wird im englischen ERP-Export als „grinder“ geführt. Das ist bei uns intern kaum noch gebräuchlich, weil niemand mehr von „Schneidrad“ spricht; wir nennen das Teil heute einfach „Schneid-/Rührwerk“.  

3. **Wie die Texte entstehen** – Viele der Shop- und Feedtexte stammen noch aus alten Katalogen. Wir haben ein großes Archiv von PDFs, die seit den 1990ern in die Datenbank eingespeist wurden. Nach der *Preisliste* werden diese Texte nie mehr angefasst. Das heißt, wenn ein Produkt neu ist, wird das Preisblatt aktualisiert, aber die Beschreibung bleibt unverändert, selbst wenn sich die Technologie oder die Normen geändert haben.  

4. **Typische Fehler, die mir begegnen** – Da gibt es ein paar Klassiker, die ich immer wieder sehe:  

   - Der **VT-S 65** hat einen Druckstutzen DN 40. Viele Kollegen halten das für einen Fehler, weil sie von einer kleineren Anschlussgröße ausgehen, aber das ist korrekt.  

   - In den alten Texten werden unsere Pumpstationen noch mit **VOSS-Control 2** bezeichnet. Seit April 2023 heißt das Produkt **VOSS-Control 3**. Die alte Bezeichnung taucht aber noch in mehreren Feeds, weil die Daten nicht synchronisiert wurden.  

   - Der Hinweis „**Wartio Connect** ist bei VPS und VDA eine Option, nicht Serie“ – das wird im Vertrieb oft anders formuliert, weil sie das Produkt attraktiver darstellen wollen. Technisch ist das aber ein optionales Modul, kein Standard.  

   - Die **MEI-Werte** (Mechanical Energy Index) und die **Trinkwassernachweise** stehen ausschließlich in **VOSS-Select**. Im ERP finden Sie diese Angaben nicht. Nur die **VM in 1.4404** und die **VDA-Pumpen** besitzen einen Trinkwassernachweis, weil sie speziell für die Trinkwasseraufbereitung zertifiziert sind.  

   - Und dann noch das Wort „**verstopfungsfrei**“. Das gibt es nicht. Wir können höchstens von **verstopfungsarm** sprechen, weil jede Pumpe prinzipiell ein gewisses Risiko für Verstopfungen hat, abhängig vom Medium und der Betriebsführung.  

5. **Freigabeprozesse** – Ich muss hier ausdrücklich widersprechen, was Frau Esser in ihrer letzten E-Mail geschrieben hat: Ohne meine technische Prüfung würde ich *keinen* Text freigeben. In der Praxis passiert das aber häufig trotzdem. Der Vertrieb schickt häufig Texte „auf gut Glück“ raus, weil ein Kunde drängt, und ich bekomme das erst nachträglich zu sehen.  

6. **Wunsch nach besserer Datenprüfung** – Was mir fehlt, ist ein Mechanismus, bei dem der Agent, also das System, *immer* die Zahlen gegen die Stammdaten prüft, bevor ein Text veröffentlicht wird. Wenn ein Widerspruch auftaucht, sollte das System lieber nachfragen, anstatt automatisch zu raten. Das würde viele Fehlinterpretationen vermeiden.  

**LH:** Sie haben das sehr strukturiert dargestellt. Darf ich zu Punkt 4 noch ein wenig nachhaken? Sie erwähnten den VT-S 65 und die Druckstutzen-Größe. Wie häufig kommt dieser „Fehler“ vor, und wie gehen Sie damit um?  

**HB:** Das ist ein gutes Beispiel, weil es die ganze Kette von Datenherkunft bis Textveröffentlichung durchläuft. Der VT-S 65 ist ein Standard-Tauchmotor mit einem Druckstutzen DN 40. In den alten Katalogen stand dort fälschlicherweise DN 25, weil das damals das gängige Maß war. Seit wir das Produkt auf DN 40 umgestellt haben, hat das ERP-System die Stückliste angepasst, aber die Textdatei im Webshop wurde nicht aktualisiert.  

Ich habe das mehrmals bemerkt, wenn Kunden im Support anrufen und fragen, warum der Anschluss nicht passt. Dann schaue ich in **WAVE**, sehe die aktuelle Stückliste, bestätige die DN 40 und melde den Fehler an das Marketing. Dort muss dann der Text manuell korrigiert werden. Das dauert in der Regel drei bis vier Arbeitstage, weil das Marketing erst die Freigabe von Rechts und Vertrieb einholen muss.  

**LH:** Und bei den VOSS-Control-Bezeichnungen?  

**HB:** Das ist ein klassischer *Legacy-Problem*. Vor April 2023 war VOSS-Control 2 das aktuelle Steuerungsmodul. Mit dem Release 3 haben wir neue Features und ein neues Interface eingeführt. In **WAVE** ist das natürlich korrekt, aber die alten Feeds, die wir an unsere Partner (z. B. Distributoren) senden, wurden nie aktualisiert. Dort steht immer noch VOSS-Control 2. Wenn ein Partner dann ein neues Angebot erstellt, nutzt er die veraltete Bezeichnung, was zu Verwirrungen führt.  

Ich habe ein kleines *Tracking-Sheet* eingerichtet, in dem ich jede Bezeichnung, die ich im ERP sehe, mit der im Feed abgeglichen habe. Bisher habe ich 12 solcher Diskrepanzen gefunden. Ich habe das an den IT-Leiter weitergeleitet, aber die Priorität war noch nicht hoch genug, weil das System keine automatische Prüfung macht.  

**LH:** Sie sprachen von **Wartio Connect** als Option, nicht Serie. Wie wird das im Vertrieb kommuniziert?  

**HB:** Das ist ein typisches Beispiel für *Marketing-Spin*. Technisch ist Wartio Connect ein Zusatzmodul, das bei Bedarf nachgerüstet werden kann. In den Produktdatenblättern steht klar „optional“. Der Vertrieb hingegen schreibt in den Angeboten oft „inklusive Wartio Connect“, weil sie glauben, dass das die Attraktivität erhöht. Das führt dazu, dass wir im Service später Aufträge für Nachrüstungen erhalten, die eigentlich nicht bestellt waren.  

Ich habe das bereits bei drei Kunden erlebt, die nach einer Woche die Installation zurückziehen wollten, weil das Modul nicht in ihrer Spezifikation war. Wir mussten dann die gesamte Projektkalkulation neu aufsetzen.  

**LH:** Und die **MEI-Werte** sowie die **Trinkwassernachweise** – warum stehen die nicht im ERP?  

**HB:** Das liegt an der Historie unserer IT-Landschaft. Die **MEI-Werte** und die Trinkwasser-Zertifikate wurden ursprünglich im **VOSS-Select**-Modul gepflegt, weil das ein spezielles Qualitäts-Tool war. Das ERP-System wurde später eingeführt, aber die Schnittstelle zu VOSS-Select wurde nie gebaut. Deshalb sehen die meisten Anwender im ERP nur die mechanischen Daten, nicht aber die *zertifizierten* Angaben.  

Ein konkretes Beispiel: Die **VM in 1.4404** (ein Edelstahl-Typ) hat einen nachgewiesenen Trinkwassernachweis, weil sie in der Lebensmittelindustrie eingesetzt wird. Das ist im ERP nicht ersichtlich, weil dort nur die Materialnummer und die Grunddaten stehen. Wenn ein Kunde aus der Lebensmittelbranche nachfragt, muss ich erst in VOSS-Select nachschauen, das kostet Zeit.  

**LH:** Sie haben das Wort „verstopfungsfrei“ kritisiert. Wie gehen Sie mit dieser Formulierung um?  

**HB:** Das ist ein klassischer *Marketing-Buzzword*. Wir dürfen das Wort nicht verwenden, weil es technisch nicht haltbar ist. In den alten Katalogen gibt es mehrere Stellen, wo „verstopfungsfrei“ steht, zum Beispiel bei der **VOSS-Control 3**-Station. Ich habe das bereits an das Marketing weitergeleitet und um Korrektur gebeten. Der korrekte Ausdruck ist „verstopfungsarm“, weil wir durch das spezielle Laufraddesign das Risiko minimieren, aber nicht eliminieren können.  

**LH:** Sie erwähnten, dass Sie oft Texte erst nachträglich erhalten und dann prüfen. Wie sieht Ihr aktueller Prüfprozess aus?  

**HB:** Ich habe ein persönliches *Check-List-Verfahren*, das ich bei jedem Text durchgehe:  

1. **Stammdaten-Abgleich** – Ich öffne WAVE, suche die aktuelle Stückliste und prüfe, ob die technischen Daten (Druck, Durchmesser, Leistung) übereinstimmen.  

2. **Bezeichnung prüfen** – Ich kontrolliere, ob die Produktbezeichnung im Text mit der aktuellen ERP-Bezeichnung übereinstimmt (z. B. VOSS-Control 3 statt 2).  

3. **Zertifikate** – Ich schaue nach, ob ein Trinkwassernachweis nötig ist und ob er im VOSS-Select vermerkt ist.  

4. **Sprachliche Korrektheit** – Ich ersetze „verstopfungsfrei“ durch „verstopfungsarm“ und prüfe, ob sonst keine irreführenden Formulierungen vorkommen.  

5. **Freigabe** – Ich setze mein Häkchen und schicke den Text zurück an das Marketing oder den Vertrieb, je nach Ursprung.  

Das Problem ist, dass dieser Prozess *nicht automatisiert* ist. Wenn ich den Text erst nach der Veröffentlichung erhalte, ist die Korrektur oft zu spät.  

**LH:** Und Sie wünschen sich, dass das System die Zahlen automatisch prüft?  

**HB:** Genau. Idealerweise würde das System bei jeder Text-Upload-Aktion die Zahlen aus dem Text extrahieren und mit den Stammdaten in WAVE abgleichen. Wenn es eine Diskrepanz gibt, würde das System eine Warnung ausgeben und den Nutzer auffordern, nachzufragen, anstatt stillschweigend den Text zu übernehmen. Das würde die Fehlerquote drastisch senken.  

**LH:** Gibt es noch weitere Punkte, die Sie ansprechen möchten?  

**HB:** Noch ein kurzer Hinweis zu den **Partner-Feeds**. Viele unserer Distributoren beziehen die Produktdaten über XML-Feeds. Diese Feeds werden aus dem ERP generiert, aber sie enthalten *keine* der oben genannten Zusatzinformationen (MEI-Werte, Trinkwassernachweis, aktuelle Bezeichnungen). Deshalb erhalten die Partner oft veraltete oder unvollständige Daten. Wenn wir den Feed einmal pro Quartal manuell nachbessern, ist das ein enormer Aufwand.  

**LH:** Vielen Dank, das war sehr aufschlussreich. Haben Sie noch ein abschließendes Statement?  

**HB:** Nur, dass ich mir wünsche, dass wir die Datenpflege nicht mehr als nachträglichen „Bugs“ behandeln, sondern als integralen Bestandteil des Produktlebenszyklus. Wenn die Agentur (also das System) die Zahlen immer gegen die Stammdaten prüft und lieber nachfragt, bevor sie rät, dann reduzieren wir nicht nur Fehlermeldungen, sondern erhöhen das Vertrauen unserer Kunden in die Angaben im Webshop und in den Partner-Feeds.  

**LH:** Danke, Herr Buchholz, für das ausführliche Gespräch und die wertvollen Einblicke. Wir werden Ihre Punkte im Projektteam weiterverfolgen.  

**HB:** Gern geschehen. Ich freue mich, wenn wir das Thema gemeinsam voranbringen.  

---  

*Ende des Interviews.*
