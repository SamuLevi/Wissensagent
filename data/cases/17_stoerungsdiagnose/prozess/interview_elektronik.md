# Interview: Dr. Tim Sievers

**Datum:** 18. September 2026  
**Teilnehmende:**  
- **LH** – Lena Hagedorn, Projektteam Digitalisierung (Interviewer-in)  
- **TS** – Dr. Tim Sievers, Leiter Elektronik, Voßkamp (seit 2012)  

**Thema:** Prozessaufnahme „Störungsdiagnose“ bei Voßkamp  

---  

**LH:** Guten Morgen, Herr Dr. Sievers! Danke, dass Sie sich die Zeit genommen haben. Wie geht’s Ihnen heute?  

**TS:** Guten Morgen, Frau Hagedorn! Ach, ganz gut, danke. Ich habe gerade noch einen Kaffee nachgeholt – das ist bei mir fast schon ein Ritual, bevor ich mich an die Technik setze. Und bei Ihnen?  

**LH:** Auch gut, danke. Ich habe gerade ein bisschen im Garten gearbeitet, das Wetter ist ja endlich wieder milder. Sie haben ja schon lange bei Voßkamp – seit 2012, richtig?  

**TS:** Ja, genau. Ich bin damals als Entwicklungsingenieur eingestiegen und habe mich dann nach ein paar Jahren zum Leiter Elektronik hochgearbeitet. Das war ein spannender Zeitraum, weil wir damals gerade die VOSS-Control-2 Plattform eingeführt haben.  

**LH:** Das klingt nach einer ereignisreichen Zeit. Und privat? Wie verbringen Sie Ihre Freizeit?  

**TS:** Ich bin verheiratet, meine Frau heißt Anna und wir haben zwei Kinder, die jetzt schon im Grundschulalter sind. Im Sommer fahren wir gern an die Ostsee, das ist unser kleiner Familienurlaub. Letztes Jahr war ich dann in Südtirol zum Wandern – das war eine tolle Abwechslung zum Büroalltag.  

**LH:** Klingt wunderbar! Jetzt aber zu unserem eigentlichen Thema – der Störungsdiagnose. Ich habe ein paar Punkte gesammelt, die ich gern mit Ihnen durchgehen würde.  

**TS:** Sehr gern, legen wir los.  

**LH:** Zunächst einmal das Kondensatorproblem bei der VOSS-Control 2 – ich habe gehört, das sei bereits erledigt?  

**TS:** Ja, das stimmt. Das war ein Thema, das wir bereits 2023 komplett aus dem Haus geschafft haben. Die betroffenen Kondensatoren wurden aus allen betroffenen Geräten ausgetauscht, und wir haben das Design so angepasst, dass das Problem künftig nicht mehr auftreten kann. Alle Geräte, die wir heute ausliefern, haben die neuen Kondensatoren.  

**LH:** Das ist ja schon mal gut zu hören. Dann gibt es ja noch das E50-Problem nach dem Firmware-Update des Gateways auf Version 2.3.  

**TS:** Genau. Nach dem Update auf 2.3 kam bei einigen Kunden der Fehler in der Wartio-Firmware auf, der sich als “E50 – Zeitüberschreitung” zeigte. Die Ursache war, dass das Gateway keinen gültigen NTP-Server konfiguriert hatte. Der Work-Around war, den NTP-Server **P52** manuell im Gateway einzutragen.  

**LH:** Und das wurde dann behoben?  

**TS:** Ja, ab Firmware 2.4 ist das Problem im Code selbst behoben – das Gateway prüft jetzt automatisch, ob ein NTP-Server konfiguriert ist, und nutzt standardmäßig den internen Zeitdienst. Allerdings ist nicht jedes Gateway bereits auf 2.4 aktualisiert. Wir haben noch ein paar Felder, wo Kunden noch auf 2.3 laufen, weil sie das Update noch nicht durchgeführt haben.  

**LH:** Verstehe. Ein weiteres Thema, das ich notiert habe: Die Hotline fragt selten nach dem Softwarestand und der Gateway-Firmware, obwohl das im Menü 5.1 steht.  

**TS:** Das ist ein Ärgernis, das wir immer wieder hören. Im Menü 5.1 ist eindeutig vermerkt, dass die aktuelle Firmware-Version angezeigt wird, und wir haben das im Service-Handbuch als ersten Schritt der Diagnose festgeschrieben. In der Praxis wird das aber von vielen Service-Mitarbeitern übergangen – oft wird direkt nach dem Symptom gefragt, ohne den genauen Softwarestand zu prüfen. Das führt dann zu unnötigen Rückfragen und Verzögerungen.  

**LH:** Und beim Frequenzumrichterbetrieb – da gibt es ja die Sache mit dem P32.  

**TS:** Ja, das ist ein klassischer Fehler. Wenn jemand beim Frequenzumrichterbetrieb den **P32** hochdreht, wird die Überwachung des Umrichters ausgehoben. Das war früher bei älteren Versionen so implementiert, weil man dachte, man muss dem Kunden die Möglichkeit geben, den Umrichter manuell zu steuern. Aber das hat die Störungsdiagnose komplett durcheinandergebracht – das System meldet dann keine Fehler mehr, weil die Überwachung deaktiviert ist.  

**LH:** Was ist die aktuelle Lösung?  

**TS:** Seit Software-Version V1.5 haben wir das Verhalten geändert. Jetzt wird das Hochdrehen von P32 nicht mehr die Überwachung deaktivieren. Stattdessen gibt das System eine Warnung aus und fordert den Bediener auf, die Einstellung zu prüfen. Das war ein wichtiges Update, weil wir sonst immer wieder Fälle hatten, bei denen ein Umrichter „still“ war, aber kein Alarm kam.  

**LH:** Das klingt nach einer sinnvollen Verbesserung. Dann gibt es noch die Connect-Alarme – diese erzeugen nur dann einen Auftrag, wenn der Kunde Alarmregeln in Wartio eingerichtet hat?  

**TS:** Richtig. Connect-Alarme sind per Definition nur ein Hinweis, dass ein Ereignis aufgetreten ist. Sie werden nicht automatisch zu einem Service-Auftrag führen, weil wir den Kunden die Möglichkeit geben wollen, selbst zu entscheiden, welche Alarme für ihn relevant sind. In Wartio kann man in den Alarmregeln festlegen, dass bestimmte Alarme sofort einen Auftrag auslösen, während andere nur protokolliert werden.  

**LH:** Und Sie würden sich wünschen, dass der Agent die aktuelle Fehlercodetabelle der gültigen Anleitung nutzt?  

**TS:** Absolut. Wir haben eine digitale Fehlercodetabelle, die immer mit der jeweils gültigen Service-Information synchronisiert ist. Leider greifen manche Techniker immer noch auf alte Ausdrucke zurück, die sie aus dem Archiv haben. Das führt zu Verwirrung, weil die Codes sich zwischen den Firmware-Versionen ändern können. Wenn der Agent stets die aktuelle Tabelle nutzt, spart das viel Zeit und reduziert Fehlinterpretationen.  

**LH:** Das leuchtet einleuchtend. Ich habe auch von der Großstörung am 14. August 2025 gehört. Können Sie das kurz schildern?  

**TS:** Das war ein einschneidendes Ereignis. An diesem Tag sind plötzlich mehrere hundert Gateways gleichzeitig offline gegangen. Der Grund war ein fehlerhafter Patch, der beim Update auf Firmware 2.3 einen Konflikt mit dem internen Watchdog-Timer erzeugt hat. Der Timer hat dann fälschlicherweise alle Gateways neu gestartet, was zu einem massiven Ausfall geführt hat. Wir haben innerhalb von wenigen Stunden einen Hot-Fix ausgerollt, aber die Kunden waren natürlich verärgert, weil die Produktion in vielen Werken stillstand.  

**LH:** Wie wurde das intern gehandhabt?  

**TS:** Wir haben sofort ein Krisen-Team aufgestellt, das die betroffenen Kunden kontaktiert und die Updates koordiniert hat. Gleichzeitig haben wir die Log-Analyse intensiviert, um herauszufinden, warum die Alarmierung nicht sofort ausgelöst wurde. Dabei haben wir festgestellt, dass die Connect-Alarme nicht automatisch zu Aufträgen geführt haben, weil die Kunden keine Alarmregeln definiert hatten. Das hat uns gezeigt, dass wir die Kommunikation zu den Alarmregeln verbessern müssen.  

**LH:** Vielen Dank für diese detaillierte Schilderung. Noch ein kurzer Blick auf die aktuelle Praxis: Wie gehen Sie mit mehreren Anliegen in einer Mail um, wenn ein Kunde mehrere Störungen meldet?  

**TS:** Das ist leider ein häufiges Szenario. Wir haben intern die Regel, dass jede einzelne Störung in einem eigenen Ticket erfasst wird, auch wenn sie per Mail zusammenkommen. Der Service-Agent muss dann die Mail aufsplitten und für jede Störung ein separates Ticket anlegen. Das sorgt zwar für mehr Aufwand, aber es erleichtert die Nachverfolgung und das Reporting.  

**LH:** Das klingt nach einem strukturierten Ansatz. Haben Sie sonst noch etwas, das Ihnen in Bezug auf die Störungsdiagnose wichtig erscheint?  

**TS:** Ich würde noch betonen, dass die Kombination aus aktueller Firmware, korrekter NTP-Konfiguration und aktivierter Überwachung die Basis für eine zuverlässige Diagnose bildet. Wenn diese Grundlagen stimmen, dann können wir mit den Alarmsystemen und den Service-Tools viel effektiver arbeiten. Und natürlich ist es immer hilfreich, wenn die Hotline die Grundinformationen – Softwarestand, Firmware-Version, aktuelle Alarmregeln – abfragt, bevor sie tiefer in die Fehlersuche einsteigt.  

**LH:** Das ist ein sehr klarer Appell. Vielen Dank, Herr Dr. Sievers, für das offene Gespräch und die vielen Einblicke.  

**TS:** Gern geschehen, Frau Hagedorn. Ich hoffe, die Aufnahmen helfen Ihnen weiter.  

---  

*Ende des Interviews.*
