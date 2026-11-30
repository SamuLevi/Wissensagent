# Interview: Thomas Wiemeler

**Datum:** 17.09.2026  
**Teilnehmende:**  
- **Thomas Wiemeler (TW)** – Vertriebsleiter, Voßkamp Pumpenwerk GmbH & Co. KG (seit 2005)  
- **Lena Hagedorn (LH)** – Controlling, Projektteam Digitalisierung  

**Thema:** Prozessaufnahme „Angebotserstellung aus Kundenanfragen“  

---

### Interview

**LH:** Guten Morgen, Herr Wiemeler. Danke, dass Sie sich Zeit für das Interview nehmen. Wir wollen den aktuellen Ablauf der Angebotserstellung aus Kundenanfragen dokumentieren. Können Sie mir zunächst einen Überblick geben, wie ein typischer Request bei Ihnen eingeht?

**TW:** Moin Lena, gern. Grundsätzlich kommt jede Anfrage über unser CRM-System **VOSS-CRM** (Version 4.3.2) rein – das können E-Mails, Web-Formulare oder Telefonate sein. Sobald ein Lead angelegt ist, wird er automatisch einer **„Angebots-Queue“** zugewiesen. Dort wird er vom Innendienst (ID) priorisiert und an den zuständigen Außendienst-Mitarbeiter (AD) weitergeleitet, wenn es sich um ein Standardprodukt handelt.

```yaml
lead:
  source: email
  timestamp: 2026-09-17T08:12:03Z
  product_category: Standard
  priority: high
  assigned_to: AD_Mueller
```

**LH:** Und was verstehen Sie unter „Standardanfrage“?

**TW:** Standard bedeutet, dass das Produkt aus unserem **Basis-Katalog** stammt – also keine Sonderausführung, keine kundenspezifische Gehäusegröße und keine Sondermaterialien. Für diese Fälle gilt intern die Vorgabe: **Angebot innerhalb von 24 Stunden** nach Eingang der Anfrage. Das ist seit 2022 festgeschrieben und wird im Dashboard als SLA-Timer angezeigt.

**LH:** Wie sieht das konkret im System aus, wenn die 24-Stunden-Frist überschritten wird?

**TW:** Der SLA-Timer wechselt von *green* zu *orange* bei 20 Stunden und zu *red* bei 24 Stunden. Dann wird ein automatischer **Escalation-Mail** an den Vertriebsleiter (also mich) und den Head of Controlling (Frau Hüttemann) gesendet. Hier ein Beispiel-Log:

```
[2026-09-17 20:15:12] SLA_WARNING: Lead #45231 – 20h elapsed, status = orange
[2026-09-17 23:58:01] SLA_BREACH: Lead #45231 – 24h elapsed, status = red
[2026-09-17 23:58:02] EMAIL_SENT: To=thomas.wiemeler@vosskamp-pumpen.example; CC=fhuttemann@vosskamp-pumpen.example; Subject="SLA Breach – Offer overdue"
```

**LH:** Sie erwähnten die Konditionenrichtlinie von Januar 2025. Können Sie die Rabattstaffeln erläutern?

**TW:** Ja, das ist ein wichtiger Punkt. Seit **01.01.2025** haben wir folgende **Rabatt-Staffel** in der **Konditionenrichtlinie** verankert:

| Ebene | Max. Rabatt (Prozentpunkte) | Genehmigungsstufe |
|-------|----------------------------|-------------------|
| Außendienst | bis **3 pp** | Direkt vom AD |
| Innendienst | bis **8 pp** | Prüfung durch ID, Freigabe im System |
| Geschäftsführung | > 8 pp | Freigabe durch GF (nur bei Sonderfällen) |

Der Innendienst muss jeden Rabatt bis 8 pp prüfen und im **VOSS-CRM** vermerken. Der Code-Block unten zeigt, wie das im System dokumentiert wird:

```json
{
  "lead_id": 45231,
  "requested_discount_pp": 5,
  "approved_by": "ID_Schulz",
  "approval_timestamp": "2026-09-17T10:45:00Z",
  "notes": "Standardprodukt, Preisnachlass innerhalb zulässiger Grenze"
}
```

**LH:** Wie gehen Sie mit Sonderrabatten um, die über E-Mails vom Außendienst kommen?

**TW:** Hier widerspreche ich ausdrücklich Frau Hüttemann. In ihrer letzten E-Mail vom 12.08.2026 fordert sie, dass wir **„Sonderrabatte aus AD-Mails ungeprüft übernehmen“**. Das kann ich nicht akzeptieren. Die Margen in einer unserer Regionen sind in den letzten Quartalen auffällig gesunken – ich nenne hier keine Namen, aber das ist ein klarer Hinweis darauf, dass dort zu großzügig rabattiert wird. Deshalb muss jeder Sonderrabatt, egal ob aus einer AD-Mail oder einem Telefonat, vom Innendienst geprüft und im System freigegeben werden, bevor er ins Angebot fließt.

```
[2026-09-16 14:22:07] AD_MAIL_RECEIVED: From=ad.mueller@vosskamp-pumpen.example; Lead=45231; SuggestedDiscount=6pp
[2026-09-16 14:45:30] ID_REVIEW: Lead=45231; Discount=6pp; Status=Approved
```

**LH:** Wie sieht das mit Messeangeboten aus? Gibt es da besondere Regeln?

**TW:** Ja, das **Messeangebot** gilt ausschließlich für Angebote, die aus **Messekontakten** resultieren – also Besucher, die wir auf der **IFAT 2026** oder ähnlichen Fachmessen treffen. Es ist nicht ein genereller Rabatt für jede Anfrage im Mai. Wir haben ein eigenes **Messe-Template** im CRM, das automatisch die **Messe-Konditionen** anlegt. Wenn ein Kunde im Mai anfragt, aber nicht von der Messe stammt, wird das normale Verfahren angewendet.

```yaml
offer_template:
  type: "Messe"
  valid_until: "2026-10-31"
  discount_pp: 4
  applicable_for: "IFAT2026 Leads"
```

**LH:** Und wie verfahren Sie bei Planungsbüros wie Lütkemeier + Brandes?

**TW:** Für **Planungsbüros** haben wir eine Sondervereinbarung. Sie erhalten **Budgetangebote** – das heißt, wir stellen einen Festpreis ohne Rabattverhandlung bereit. Das Angebot wird vom Innendienst erstellt, aber der Rabatt-Mechanismus wird im System deaktiviert. Der Kunde bekommt einen **„No-Negotiation“-Hinweis** im Angebotstext. Das spart Zeit und hält die Marge stabil.

```text
--- Budgetangebot ---
Kunde: Lütkemeier + Brandes GmbH
Produkt: Pumpenmodell X100
Preis: € 12.500,00 (inkl. 0 % Rabatt)
Hinweis: Dieses Angebot ist verbindlich und nicht verhandelbar.
--------------------
```

**LH:** Wie stellen Sie sicher, dass der Agent (also der Außendienst) nie selbst Rabatte vergibt und Rückfragen sauber formuliert?

**TW:** Wir haben im CRM ein **„No-Discount-By-AD“**-Flag. Wenn ein AD versucht, einen Rabatt manuell einzutragen, wird das Feld gesperrt und ein Hinweis erscheint: *„Rabatte dürfen nur vom Innendienst oder der Geschäftsführung vergeben werden.“* Zudem muss jede Rückfrage an den Kunden über das **Ticket-System** (Ticket-System) laufen, damit wir die Kommunikation nachverfolgen können.

```yaml
ad_discount_attempt:
  user: ad.mueller
  field: discount_pp
  action: blocked
  reason: "Only ID or GF may set discounts"
```

**LH:** Können Sie ein konkretes Beispiel geben, wie ein Ticket für eine Rückfrage aussieht?

**TW:** Klar, hier ein typisches Ticket:

```
[TICKET-20260917-018]
Betreff: Rückfrage zum Liefertermin – Lead #45231
Erstellt von: ad.mueller@vosskamp-pumpen.example
Zugewiesen an: id_schulz@vosskamp-pumpen.example
Beschreibung:
> Kunde fragt, ob wir die Lieferung bis 30.10.2026 garantieren können.
> Bitte prüfen Sie die Verfügbarkeit und geben Sie ggf. einen Hinweis zur Lieferzeit.
```

Der Innendienst prüft die Lagerbestände, fügt die Information in das Angebot ein und schließt das Ticket mit einem Kommentar.

**LH:** Wie wird die Einhaltung der 24-Stunden-Frist bei Standardanfragen gemessen?

**TW:** Im Reporting-Dashboard gibt es ein **KPI-Widget** „Average Offer Creation Time“. Der aktuelle Durchschnitt liegt bei **19,6 Stunden** – das ist gut, aber wir haben noch ein paar Ausreißer. Die Daten werden wöchentlich im Controlling-Meeting besprochen. Hier ein Auszug aus dem letzten Report:

```csv
Week,Avg_Time_h,Offers_>24h
2026-W35,19.6,3
2026-W36,20.1,5
2026-W37,18.9,2
```

**LH:** Gibt es besondere Herausforderungen bei der Umsetzung der Rabatt-Richtlinie?

**TW:** Ja, vor allem die **Region-Marge-Analyse**. Wir haben festgestellt, dass in einer Region (ich nenne sie nicht) die durchschnittliche Marge um **2 %** unter dem Unternehmens-Durchschnitt liegt. Das liegt wahrscheinlich an zu häufigen Sonderrabatten, die nicht geprüft wurden. Deshalb haben wir den Prozess verschärft: Jeder Sonderrabatt muss jetzt zwingend vom Innendienst freigegeben werden, bevor das Angebot verschickt wird. Das führt zu mehr Transparenz und verhindert „unbeabsichtigte“ Preisnachlässe.

**LH:** Wie sieht die Kommunikation zwischen Innendienst und Außendienst im Detail aus, wenn ein Rabatt geprüft werden muss?

**TW:** Der Innendienst legt einen **„Discount Review“-Eintrag** im CRM an und taggt den zuständigen AD. Der AD bekommt eine Benachrichtigung per Teams und kann dann Rückfragen stellen. Der gesamte Dialog wird im **„Comments“-Feld** festgehalten. Beispiel:

```markdown
**ID_Schulz (2026-09-17 09:30):**  
Bitte prüfen Sie, ob der vorgeschlagene 6 pp-Rabatt für das Standardmodell X100 zulässig ist. Laut Konditionenmaximalwert für AD-Rabatte ist 3 pp.

**AD_Mueller (2026-09-17 09:45):**  
Kunde ist ein Bestandskunde mit hohem Jahresvolumen. Wir würden gerne 6 pp gewähren, um das Geschäft zu sichern.

**ID_Schulz (2026-09-17 10:05):**  
Genehmigt. Wir dokumentieren 6 pp als Ausnahme gemäß §2.3 der Konditionenrichtlinie (Ausnahmegenehmigung durch ID).  
```

**LH:** Abschließend, welche Punkte sehen Sie als kritisch für die Digitalisierung dieses Prozesses?

**TW:** Aus meiner Sicht muss das **Automatisierungs-Level** im CRM weiter steigen – insbesondere bei der **SLA-Überwachung** und der **Rabatt-Validierung**. Wir benötigen ein **Rule-Engine-Modul**, das sofort prüft, ob ein vorgeschlagener Rabatt innerhalb der erlaubten Grenzen liegt und den AD blockiert, falls nicht. Außerdem wäre ein **Dashboard-Widget** hilfreich, das die **Marge-Entwicklung pro Region** in Echtzeit anzeigt, damit wir frühzeitig eingreifen können. Das sind aber Themen für das nächste Projekt, nicht für unser aktuelles Interview.  

**LH:** Vielen Dank, Herr Wiemeler, für die detaillierten Einblicke. Das war sehr hilfreich für unsere Prozessaufnahme.  

**TW:** Gern geschehen, Lena. Ich freue mich, wenn das Ergebnis dazu beiträgt, unsere Angebotserstellung noch effizienter zu machen.
