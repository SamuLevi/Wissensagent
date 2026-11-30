# Interview mit Yusuf Demir – Sachbearbeiter Debitorenbuchhaltung
**Datum:** 09.09.2026 | **Ort:** Hauptsitz Voßkamp Pumpenwerk, Am Pumpenwerk 1, Verl, Büro Debitorenbuchhaltung | **Dauer:** ca. 50 Minuten

**I:** Guten Morgen, Herr Demir. Danke, dass Sie sich die Zeit nehmen. Wir wollen heute über die Bankabstimmung und die Zuordnung von Zahlungseingängen sprechen. Wie starten Sie Ihren Tag in der Debitorenbuchhaltung?

**YD:** Moin, also jeden Morgen rufe ich zuerst die Kontoauszüge über unser Online‑Bank‑Portal ZahlWerk ab. Das gilt für das Hauptkonto bei der Nordwest Handelsbank und das Zweitkonto bei der Ems‑Weser Volksbank. Ich lade die Dateien gleich runter und lege sie im Ordner „Bankauszüge 2026“ ab.

**I:** Und wie viele Buchungszeilen kommen durchschnittlich pro Monat rein?

**YD:** Im Schnitt sind das etwa 731 Buchungszeilen pro Monat auf beiden Konten zusammen. Also fast 25 Zeilen pro Tag, wenn man das auf die Arbeitstage verteilt.

**I:** Seit wann nutzen Sie das camt.053‑Format?

**YD:** Seit dem 01.11.2025. Vorher war das noch MT940. Das camt.053 ist zwar moderner, aber ehrlich gesagt hat es die Arbeit eher schwieriger gemacht.

**I:** Warum das?

**YD:** Bei camt.053 bekommen wir die Sammelbuchungen – zum Beispiel den SEPA‑Lastschrifteinzug – nur als Gesamtsumme. Die Einzelposten muss ich dann aus der Einreichungsliste holen, also extra öffnen und zuordnen. Das kostet Zeit, weil ich erst die Liste finden, dann die einzelnen Buchungen nachschlagen muss.

**I:** Wie gehen Sie mit den Kundenzahlungen um, die nicht eindeutig zuordenbar sind?

**YD:** Da gibt's jede Menge Varianten. Viele Kunden schreiben die Rechnungsnummer ohne Präfix, das ist okay, aber oft kommen Zahlendreher rein – zum Beispiel 123456 statt 123465. Dann gibt's Kunden, die statt der Rechnungsnummer die Auftragsnummer angeben, oder gar nichts. Kommunen schreiben häufig ein Kassenzeichen, das wir dann im System nachschlagen müssen.

**I:** Und was passiert, wenn das nicht ausreicht?

**YD:** Dann muss ich im System nach dem Betrag und dem Zahlungseingang suchen, manchmal im Buchhaltungssystem‑Kundenstamm, manchmal im alten Excel‑Register. Das ist ziemlich mühsam, weil ich mehrere Kandidaten prüfen muss, ob die Zahlung wirklich zu dieser Rechnung gehört.

**I:** Wie häufig erhalten Sie denn sauber zugeordnete Zahlungen?

**YD:** Ich würde sagen, nur jede dritte Zahlung kommt sauber mit Rechnungsnummer und Betrag. Der Rest ist ein Rätselraten.

**I:** Das klingt nach viel Handarbeit. Gibt es bestimmte Kundengruppen, die besonders problematisch sind?

**YD:** Ja, zum Beispiel der Einkaufsverbund – unser Zentralregulierer – zahlt für mehrere Großhändler in einer Summe mit einem Avis. Da muss ich die Gesamtsumme auf die einzelnen Rechnungen aufteilen, weil die einzelnen Beträge nicht im Avis stehen.

**I:** Wie handhaben Sie die internationalen Kunden, etwa aus der Schweiz oder Polen?

**YD:** Die Schweizer Kunden zahlen teilweise in CHF, die polnischen in PLN. Die Kursdifferenzen werden auf eigene Konten gebucht, weil wir die Wechselkurse nicht automatisch zuordnen lassen. Das heißt, ich muss den Kurs vom Zahlungsdatum hernehmen und die Differenz manuell buchen.

**I:** Gibt es noch alte Konten, die noch genutzt werden?

**YD:** Ja, einige Kunden überweisen immer noch auf das alte Konto bei der Ems‑Weser Volksbank. Dieses Konto ist eigentlich nur für Löhne und Steuern gedacht, aber wir bekommen immer wieder Zahlungseingänge dort. Dann muss ich die Zahlung erst auf das richtige Konto umbuchen.

**I:** Wie gehen Sie mit Rücklastschriften um?

**YD:** Rücklastschriften wie MD06 oder AC04 kosten uns Gebühren. Seit 2023 ziehen wir bei 24 Kunden per SEPA‑Firmenlastschrift ein, um das Risiko zu reduzieren. Trotzdem kommen Rücklastschriften vor, dann muss ich die Mahnung starten und die Gebühr verbuchen.

**I:** Haben Sie aktuell offene Fälle?

**YD:** Ja, Ende September 2026 waren noch 28 Zahlungen ungeklärt auf dem Konto 1370. Das ist das Konto, das wir für die Debitorenbuchhaltung nutzen. Ich arbeite gerade daran, die letzten offenen Zuordnungen zu erledigen.

**I:** Gibt es spezielle Fälle, die besonders knifflig sind?

**YD:** Manchmal zahlen Generalunternehmer für eine Kommune deren Rechnung. Dann steht im Verwendungszweck der Name des Generalunternehmers, aber das Geld ist eigentlich für die Kommune bestimmt. Ich muss dann im System prüfen, ob die Kommune bereits eine offene Rechnung hat und die Zahlung dort verbuchen.

**I:** Wie sieht Ihr Vorgehen aus, wenn Sie eine Zahlung nicht sofort zuordnen können?

**YD:** Ich lege die Buchung in einen „Unklar“-Ordner, markiere sie im System und setze ein Erinnerungsticket. Dann gehe ich die Kundendatenbank durch, rufe ggf. den Kunden an oder schicke eine Rückfrage‑Mail. Oft dauert das ein paar Tage, bis ich die nötigen Infos habe.

**I:** Nutzen Sie irgendwelche Hilfsmittel, um die Arbeit zu erleichtern?

**YD:** Ich habe mir ein kleines Skript in Python geschrieben, das die Einreichungsliste aus dem camt.053‑Export ausliest und die Einzelposten automatisch in ein Excel‑Sheet überträgt. Das spart mir zumindest das manuelle Kopieren. Aber die eigentliche Zuordnung bleibt immer noch ein manueller Schritt.

**I:** Wie würden Sie das aktuelle Verfahren insgesamt bewerten?

**YD:** Ich finde das System insgesamt zu fehleranfällig und zu viel Handarbeit. Das camt.053‑Format sollte eigentlich die Arbeit erleichtern, aber weil die Einzelposten nicht mitgeliefert werden, wird es eher komplizierter. Wenn wir mehr Standardisierung bei den Kunden bekommen würden – also immer die Rechnungsnummer korrekt angeben – wäre das ein riesiger Fortschritt.

**I:** Haben Sie Ideen, wie man die Prozesse verbessern könnte?

**YD:** Ich würde vorschlagen, dass wir unseren Kunden ein standardisiertes Zahlungsformat vorschreiben, zum Beispiel immer das Präfix „VP‑“ vor der Rechnungsnummer. Außerdem wäre ein automatischer Abgleich der SEPA‑Lastschrift‑Summen mit den offenen Posten im System super. Und vielleicht könnten wir das alte Volksbank‑Konto endgültig schließen, damit keine Verwechslungen mehr entstehen.

**I:** Vielen Dank, Herr Demir, für die ausführlichen Einblicke. Das war sehr hilfreich.

**YD:** Gern geschehen, ich hoffe, das hilft bei der Optimierung.
