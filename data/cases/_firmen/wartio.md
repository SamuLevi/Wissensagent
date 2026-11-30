# Wartio GmbH

*Firmenporträt für die Projektgruppen. Stand: 30. September 2026.*

## Auf einen Blick

| | |
|---|---|
| Rechtsform | GmbH, Amtsgericht Leipzig HRB 33418 |
| Sitz | Werkstättenhof 3, 04229 Leipzig (Sachsen) |
| Gegründet | 12. April 2016 |
| Gründer | Jonas Albrecht (CEO) und Mira Okafor (CTO) |
| Geschäftsführung | Jonas Albrecht, Mira Okafor; Katrin Seidel ist COO und Head of Finance (Prokuristin) |
| Beschäftigte | 41 (2026): 33 im Büro Leipzig, 8 remote (Deutschland, Polen, Portugal) |
| Kunden | 118 (2023), 146 (2024), 171 (2025), 183 (September 2026) |
| Wiederkehrender Jahresumsatz (ARR) | ca. 2,3 Mio. € (2023), 3,0 Mio. € (2024), 3,6 Mio. € (2025), 4,1 Mio. € (September 2026) |
| Finanzierung | Seed 2019: 2,5 Mio. € (Elster Ventures, Saxonia Seed Fonds); Series A Juni 2023: 9 Mio. € (Northbridge Industrial Capital, Elster Ventures) |
| Internet | www.wartio.example; Dokumentation docs.wartio.example; Support-Tracker support.wartio.example |
| Arbeitssprache | intern Englisch, mit deutschen Kunden Deutsch |

## Was Wartio macht

Wartio ist ein Software-as-a-Service-Anbieter für Instandhaltung und technischen Außendienst. Die Kunden sind
Maschinen- und Anlagenbauer mit eigenem Service, Stadtwerke und Wasserverbände, Gebäudetechnik- und
Facility-Dienstleister sowie Servicebetriebe.

**Wartio** (Kernprodukt): Arbeitsaufträge, Anlagenregister, Wartungspläne (auch zählerbasiert), Techniker-App für iOS
und Android mit Offline-Synchronisation, Checklisten, Ersatzteile, Berichte und Exporte, Programmierschnittstelle (API v2
mit Webhooks; API v1 wird zum 31.12.2026 abgeschaltet), Kundenportal (seit 2026, Beta), Audit-Log, Single Sign-on (OIDC,
seit 2026 auch SAML).

**Wartio Connect** (Telemetrie-Zusatzmodul): ein Gateway, das entweder in der Pumpensteuerung VOSS-Control 3 von
Voßkamp eingebaut ist oder als Nachrüstbox WG-200 geliefert wird, dazu ein Cloud-Dashboard mit Zeitreihen, Alarmregeln und
der Möglichkeit, aus einem Alarm automatisch einen Arbeitsauftrag zu erzeugen. Seit 2026 gibt es regelbasierte
Wartungshinweise aus den Telemetriedaten.

**Preise** (seit 1. Oktober 2025, netto):

| Paket | Preis |
|---|---|
| Professional | 54 € je Nutzer und Monat |
| Enterprise | auf Anfrage, ab 1.800 € je Monat |
| Connect-Gateway WG-200 | 740 € einmalig |
| Connect je angebundenem Gerät | 15 € je Monat |

Bis September 2025 gab es zusätzlich das Paket *Starter* (29 € je Nutzer und Monat, höchstens 5 Nutzer); Professional
kostete 49 €, Connect 690 € (Gateway) und 12 € je Gerät. Bestehende Starter-Kunden behielten ihren Tarif bis zum
30. September 2026.

**Versionen (Stand September 2026):** Web und API 5.5 (8. September 2026), Techniker-App 4.3, Gateway-Firmware 2.4 mit
signierten Firmware-Images.

## Geschichte

| Jahr | Ereignis |
|---|---|
| 2016 | Gründung in Leipzig durch Jonas Albrecht (vorher Instandhaltungsingenieur bei einem kommunalen Versorger) und Mira Okafor (vorher Softwareentwicklerin bei einem Logistik-Start-up). |
| 2019 | Seed-Finanzierung über 2,5 Mio. €. |
| 2021 | Partnerschaft mit der Voßkamp Pumpenwerk GmbH & Co. KG. |
| 2023 | Wartio Connect geht mit VOSS-Control 3 in Serie (April); Series A über 9 Mio. € (Juni). |
| 2024 | Neues Berechtigungsmodell und Single Sign-on (Version 4.0, Februar); IFAT-Gemeinschaftsstand mit Voßkamp (Mai); Zertifizierung nach ISO/IEC 27001 (Mai). |
| 2025 | Größere Störung der mobilen Synchronisation am 18. März (rund 9 Stunden), mit Post-Mortem. API v2 (Mai). Elif Yıldız beginnt im Juni als Head of Security. Version 5.0 mit neuen Paketen und Preisen, neuem Design und Audit-Log (1. Oktober). |
| 2026 | Kundenportal (Beta) und Vorlagen-Marktplatz für Checklisten (Februar). Externer Penetrationstest (April). Zehn Jahre Wartio (April). IFAT mit Voßkamp (Mai). Seit 11. September gelten die Meldepflichten des Cyber Resilience Act für die Gateway-Firmware. |

## Organisation

| Bereich | Leitung | Köpfe ca. |
|---|---|---|
| Management | Jonas Albrecht (CEO), Mira Okafor (CTO), Katrin Seidel (COO / Head of Finance) | 3 |
| Engineering | Tobias Lang (Engineering Manager); Teams Backend (7), Frontend (4), Mobile (3), Platform/SRE (3, Lead: Arjun Patel), IoT/Firmware (2), QA (2) | 22 |
| Product and Design | Sofia Marquardt (Head of Product) | 3 |
| Customer Success and Support | Hannah Brückner (Support Lead) | 5 |
| Sales and Marketing | Daniel Voigt (Head of Sales) | 5 |
| Security | Elif Yıldız (Head of Security, seit Juni 2025) | 1 |
| Finance, People and Office | unter der COO | 2 |

Engineering berichtet an die CTO, Vertrieb, Kundenbetreuung, Produkt und Sicherheit berichten an den CEO, Finanzen,
Personal und Büro an die COO.

## Technik und Systeme

| Bereich | Einsatz |
|---|---|
| Backend | Python 3.11, FastAPI, SQLAlchemy, PostgreSQL 15 mit TimescaleDB, Redis, Celery; mandantenfähig (ein Schema je Kunde) |
| Web-Frontend | TypeScript, React |
| Mobile | React Native mit Offline-Synchronisationswarteschlange |
| Gateway | Python-Agent auf dem Gateway, kleine C-Firmware für Modem und IO-Platine, MQTT |
| Betrieb | Kubernetes bei einem deutschen Cloud-Anbieter, Terraform, Prometheus, Grafana, Loki |
| Code und Tickets | Gitea (selbst betrieben) mit Gitea Actions für CI; öffentlicher Support-Tracker (Repository wartio/support) |
| Vertrieb | Dealbook CRM; das Demo-Formular auf wartio.example landet dort als Lead |
| Support | Postfach support@wartio.example; Mails werden als Issues in den Tracker übernommen. Seit März 2024 gibt es eine Issue-Vorlage. |
| Wissen | internes Handbuch („Handbook", Wiki) auf Englisch |

## Kultur

Wartio ist ein Start-up, das erwachsen wird: flache Hierarchien, Duzen, Englisch als gemeinsame Sprache eines
internationalen Teams, viel Remote-Arbeit. Jeden Freitag verschickt die Geschäftsführung ein kurzes Update, einmal im
Monat gibt es ein All-Hands. Mit Zertifizierung, Sicherheitsverantwortlicher, Pentest und Cyber Resilience Act sind in
den letzten Jahren mehr Prozesse und Dokumentationspflichten dazugekommen, nicht immer zur Freude aller. Der Support ist
klein und muss viele unvollständige Meldungen einordnen; der Vertrieb qualifiziert eingehende Anfragen von Hand.

## Verbindungen zu den anderen Projektfirmen

- **Voßkamp Pumpenwerk (Verl):** größter Referenzkunde (seit 2021, rund 30 Nutzer im Service), Partner für
  Wartio Connect in der VOSS-Control 3, gemeinsamer IFAT-Stand. Voßkamp-Techniker melden Probleme im Support-Tracker.
- **Lütkemeier + Brandes (Hannover):** empfiehlt Wartio Connect in Betriebskonzepten für Pumpwerke und ist ein möglicher
  Vertriebspartner.
- Viele Stadtwerke und Verbände sind Kunden oder Interessenten.

## Projektfälle bei Wartio

03 Support-Triage · 05 Lead-Qualifizierung · 13 Wettbewerbsbeobachtung · 14 Security-Review ·
15 Wartung von Abhängigkeiten · 16 Incident-Analyse
