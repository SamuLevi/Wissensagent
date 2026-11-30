# WAVE ERP – Datenexport

**Voßkamp Pumpenwerk GmbH & Co. KG, IT / ERP-Betreuung**
Export-Stichtag: 30.09.2026, 22:40 Uhr (Nachtlauf). Erstellt von Slavko Kraus (ERP-Betreuung), fachlich abgestimmt mit Petra Kötter (Rechnungswesen).
Zweck: Bereitstellung für das Projekt „KI-gestützte Prozessautomatisierung" (Hochschulkooperation WS 2026/27). Bitte vertraulich behandeln, die Daten enthalten Kunden- und Lieferantendaten.

## Was ist drin?

- **WAVE ERP** ist seit dem **01.07.2024** unser führendes System (Vertrieb, Einkauf, Lager, Fertigungsmeldungen, Finanzbuchhaltung).
  Der Export enthält die **Stammdaten** (inkl. der aus Kolibri übernommenen Kunden, Lieferanten und Artikel) und alle **Bewegungsdaten ab 01.07.2024**.
  Zusätzlich sind die bei der Umstellung **offenen** Kolibri-Belege enthalten (offene Aufträge, offene Bestellungen, offene Posten), gekennzeichnet über `migriert` bzw. `rechnungsart = 'AB'`.
- **Kolibri ERP** (Altsystem bis 30.06.2024) liegt als Archivexport im Unterordner `kolibri_legacy/` (01.01.2023 bis 30.06.2024, eigenes Format, siehe dort `FELDBESCHREIBUNG.TXT`). Ältere Daten nur auf Anfrage aus dem Kolibri-Lesezugriff.
- Servicedaten (Wartungs-/Störungsaufträge, Anlagenregister, Connect-Alarme) liegen **nicht** im ERP, sondern in Wartio (separater Export der Serviceabteilung, `../wartio_export/`). Die Verbindung läuft über Seriennummer, Kundennummer und Rechnungsnummer.
- Kontoauszüge (ZahlWerk) und die Belege aus ArchivPlus (Eingangsrechnungen als PDF/XML) sind **nicht** Teil dieses Exports.

## Laden

```
PGHOST=localhost PGUSER=postgres PGDATABASE=vosskamp ./load_postgres.sh
```
`schema.sql` legt das Schema `wave` an (Tabellen- und Spaltenkommentare in der DB). CSV: UTF-8, Trennzeichen Komma, Dezimalpunkt, Datum ISO, leere Felder = NULL.
Fremdschlüssel sind als `NOT VALID` angelegt, weil migrierte Altbelege nicht immer vollständig referenzierbar sind.

## Tabellen

**Stammdaten**

| Tabelle | Zeilen | Inhalt |
|---|---:|---|
| `mitarbeiter` | 275 | Benutzer/Mitarbeiter (Auszug aus Personalstamm, nur ERP-relevante Felder) |
| `vertriebsgebiet` | 6 | Vertriebsgebiete |
| `kostenstelle` | 25 | Kostenstellen (vierstellig; Kolibri hatte zweistellige KST) |
| `kostentraeger` | 10 | Kostenträger (Produktlinien) für Erlöse |
| `sachkonto` | 88 | Sachkonten (SKR04, Auszug der bebuchten Konten) |
| `zahlungsbedingung` | 14 | Zahlungsbedingungen Debitoren (ZB..) und Kreditoren (LZ..) |
| `rabattgruppe` | 6 | Standard-Rabattgruppen auf Listenpreis |
| `kunde` | 602 | Kundenstamm (Debitoren). Migrierte Kunden tragen die Kolibri-Nummer in alt_kunden_nr. |
| `kunde_adresse` | 1.994 | Liefer-, Objekt- und Baustellenadressen der Kunden (adress_id = kunden_nr-lfd) |
| `ansprechpartner` | 1.278 | Ansprechpartner bei Kunden und Lieferanten |
| `rabattvereinbarung` | 259 | Kundenindividuelle Zusatzrabatte (zusätzlich zur Rabattgruppe, additiv auf Rabatt 1) |
| `lieferant` | 65 | Lieferantenstamm (Kreditoren); Nummern 1:1 aus Kolibri übernommen |
| `artikel` | 472 | Artikelstamm: Verkaufsartikel (FE/ET/DL), Einkaufsmaterial (RHB). Neue Nummern nur für Ersatzteile (alt: ET-xxxx) |
| `stueckliste` | 2.069 | Vereinfachte Stücklisten (eine Ebene; Unterbaugruppen Pumpe/Steuerung bei Stationen und DEA als eigene Position) |
| `preisliste` | 8 | Preislisten. Preisänderung jeweils zum 01.01.; Dosiertechnik (VDS, ex Hellweg) mit eigener Liste |
| `preisliste_position` | 1.160 | Listenpreise netto je Einheit |
| `ek_preis` | 712 | Einkaufspreise Material je Lieferant und Jahr |

**Vertrieb**

| Tabelle | Zeilen | Inhalt |
|---|---:|---|
| `angebot` | 12.407 | Angebote (ab 01.07.2024; offene Kolibri-Angebote wurden nicht migriert). Revisionen: angebot_nr mit Suffix -2/-3 |
| `angebot_position` | 31.894 | Angebotspositionen. nettopreis = listenpreis*(1-rabatt1)*(1-rabatt2) |
| `auftrag` | 6.089 | Kundenaufträge ab 01.07.2024 sowie bei Umstellung offene Kolibri-Aufträge (migriert=true, alt_auftrag_nr). Status siehe README (Bug WAVE-1187) |
| `auftrag_position` | 14.729 | Auftragspositionen (Mengen geliefert/fakturiert inkl. evtl. Kolibri-Teillieferungen) |
| `lieferschein` | 6.744 | Lieferscheine ab 01.07.2024 |
| `lieferschein_position` | 13.109 |  |
| `fertigungsauftrag` | 4.249 | Fertigungsaufträge ab 01.07.2024 (Fertigmeldung). Lager = Serienfertigung auf Lager, Auftrag = auftragsbezogen |
| `seriennummer` | 66.471 | Seriennummern Pumpen, Stationen, DEA, Steuerungen, Dosiertechnik. Aus Kolibri übernommen: Lieferungen ab 01.01.2023 (fa_nr dann Kolibri-FA) |

**Fakturierung, Debitoren**

| Tabelle | Zeilen | Inhalt |
|---|---:|---|
| `rechnung` | 14.908 | Ausgangsrechnungen (RE), Anzahlungsrechnungen (AZ), Gutschriften (GS) ab 01.07.2024 sowie übernommene offene Posten aus Kolibri (AB) |
| `rechnung_position` | 28.690 | Rechnungspositionen mit Erlöskonto und Kostenträger |
| `zahlungseingang` | 13.894 | Zahlungseingänge lt. Kontoauszug (Bankimport), gebucht ab 01.07.2024. Negative Beträge = Rückzahlungen an Kunden |
| `zahlung_zuordnung` | 14.607 | Ausgleich offener Posten (Zahlung, Skonto, Differenzen, Verrechnung Gutschriften, Storno-Ausgleich, Ausbuchung) |
| `mahnlauf` | 116 | Mahnläufe (wöchentlich mittwochs) |
| `mahnung` | 2.098 | Mahnschreiben je Kunde und Lauf. Gebühren werden nicht als Forderung gebucht (nur Ausweis im Schreiben) |
| `mahnung_position` | 3.041 |  |
| `wartungsvertrag` | 346 | Wartungsverträge (Abrechnung jährlich im Voraus, Januar). Anlagen siehe wartungsvertrag_anlage (Wartio-Asset-IDs) |
| `wartungsvertrag_anlage` | 1.607 |  |

**Einkauf, Kreditoren**

| Tabelle | Zeilen | Inhalt |
|---|---:|---|
| `bestellung` | 4.733 | Bestellungen ab 01.07.2024 und offene Kolibri-Bestellungen (migriert) |
| `bestellung_position` | 22.836 |  |
| `wareneingang` | 4.776 | Wareneingänge ab 01.07.2024 |
| `wareneingang_position` | 23.083 |  |
| `eingangsrechnung` | 5.283 | Eingangsrechnungen als gebuchte Belege (Rechnungsdokumente im DMS ArchivPlus). ab 01.07.2024 gebucht sowie offene Kolibri-Posten (AB) |
| `eingangsrechnung_position` | 23.551 | Kontierung der Eingangsrechnung |
| `zahlungslauf` | 225 | Zahlungsläufe Kreditoren (Di/Fr), SEPA-Datei an Bank |
| `zahlungsausgang` | 3.984 | Zahlungsausgänge an Lieferanten (Überweisung aus Zahlungslauf oder Lastschrift); valuta = Belastung Bankkonto |
| `zahlungsausgang_zuordnung` | 5.181 |  |

**Lager**

| Tabelle | Zeilen | Inhalt |
|---|---:|---|
| `charge` | 1.419 | Chargen (Lieferantenlose) chargenpflichtiger Materialien ab 2023 |
| `lagerbewegung` | 106.015 | Lagerbewegungen (vereinfacht) ab 01.07.2024. UE = Bestandsübernahme Kolibri. Typen: WE, RL, VE, FM, LA, SV, UM, VS, IN |
| `lagerbestand_stichtag` | 1.307 | Bestände und Werte zu Stichtagen (Inventur bzw. Monatsabschluss) |

**Finanzbuchhaltung**

| Tabelle | Zeilen | Inhalt |
|---|---:|---|
| `fibu_buchung` | 39.448 | Buchungsjournal Kopf (Geschäftsjahr = Kalenderjahr; 2024 ab Saldenübernahme 01.07.2024). Salden je GJ inkl. EB-Buchungen bilden |
| `fibu_buchungszeile` | 112.815 | Buchungszeilen (Soll/Haben). personenkonto = Debitor (kunden_nr) bzw. Kreditor (lieferanten_nr) auf Sammelkonten 1200/3300 |

## Nummernkreise

| Beleg | WAVE (ab 07/2024) | Kolibri (bis 06/2024) |
|---|---|---|
| Kunde | `1xxxxx` (6-stellig) | `K-xxxxx` (Regel: K-10234 → 110234) |
| Lieferant | `70xxx` (unverändert übernommen) | `70xxx` |
| Ersatzteil | `41xxxxx` | `ET-xxxx` (Mapping `kolibri_legacy/MIGR_ARTIKEL.CSV`) |
| Angebot | `AN26-10001` (Revision: `-2`, `-3`) | `YY1nnnn` |
| Auftrag | `AU26-10001` | `YY2nnnn` |
| Lieferschein | `LS26-10001` | `YY3nnnn` |
| Rechnung / Anzahlungsrechnung | `RE26-10001` | `YY4nnnn` |
| Gutschrift | `GS26-10001` | `YY5nnnn` |
| Bestellung | `BE26-10001` | `YY6nnnn` |
| Wareneingang | `WE26-10001` | `YY7nnnn` |
| Eingangsrechnung (interne Belegnr.) | `ER26-10001` | `YY8nnnn` |
| Zahlungseingang / -ausgang | `ZE26-…` / `ZA26-…` | `YY9nnnn` / `AYYnnnnn` |
| Fertigungsauftrag | `FA26-…` | `FYYnnnn` |
| Übernommener offener Posten | `AB` + Kolibri-Nummer | – |

Seriennummern: Pumpen `JJKW-nnnnn` (Jahr/Kalenderwoche der Fertigmeldung + laufende Nummer), Stationen `VPS-JJ-nnnn`, Druckerhöhungsanlagen `VDA-JJ-nnnn`, Steuerungen `C3-JJnnnnn` bzw. `C2-…`, Dosiertechnik Soest `HDJJnnnn` (alte Hellweg-Systematik).

## Hinweise und bekannte Eigenheiten (bitte lesen)

1. **Zeitstempel**: Alle `erfasst_am`-Felder sind in **UTC** gespeichert (WAVE-Standard), Belegdaten (`…datum`) in lokaler Zeit. Ein Auftrag „erfasst 06:30" wurde also um 07:30/08:30 Uhr erfasst.
2. **Alte Kundennummern**: Migrierte Kunden haben die Kolibri-Nummer in `kunde.alt_kunden_nr`. Viele Kunden schreiben in Mails und Überweisungen weiterhin die alte Nummer.
3. **Ersatzteilnummern** wurden mit WAVE neu vergeben; die alte ET-Nummer steht in `artikel.alt_artikel_nr`. Pumpen, Stationen usw. behielten ihre Nummern.
4. **Offene Posten aus Kolibri** sind als `rechnung.rechnungsart = 'AB'` mit dem bei Übernahme **offenen** Betrag in `brutto` geführt (Kolibri-Nummer in `alt_rechnungs_nr`, keine Positionen). Guthaben aus nicht zugeordneten Zahlungen stehen als negative AB-Posten. Für Eingangsrechnungen gilt dasselbe (`eingangsrechnung.rechnungsart = 'AB'`).
5. **Angebote wurden nicht migriert.** Aufträge, die auf ein Kolibri-Angebot zurückgehen, tragen die alte Nummer nur als Text (`alt_angebot_nr`).
6. **Seriennummern** wurden ab Lieferdatum 01.01.2023 aus Kolibri übernommen (`migriert = true`). Bei diesen verweist `fa_nr` auf den Kolibri-Fertigungsauftrag (`kolibri_legacy/FAUFTR.CSV`).
7. **Freitextfelder** (`bestellnr_kunde`, `bemerkung`, `objekt`, `verwendungszweck`, Lieferanten-Rechnungsnummern) sind so, wie sie erfasst wurden: Abkürzungen, Tippfehler, mal alte, mal neue Nummern. Beim Kolibri-Import sind bei einzelnen Kunden Umlaute kaputtgegangen.
8. **Rabatte**: `rabatt1_pct` = Kundenrabatt (Rabattgruppe, ggf. zzgl. Rabattvereinbarung), `rabatt2_pct` = Sonder-/Projektrabatt (Freigabe durch Außendienst bzw. Vertriebsleitung). `nettopreis = listenpreis × (1 − rabatt1) × (1 − rabatt2)`, kaufmännisch gerundet.
9. **Preise**: Preislisten gelten jeweils ab 01.01. (Dosiertechnik/VDS mit eigener Liste). Angebotspreise gelten bis `gueltig_bis`, daher sind Januar-Aufträge mit Vorjahrespreisen normal.
10. **Finanzbuchhaltung**: SKR04, Geschäftsjahr = Kalenderjahr. Das GJ 2024 beginnt in WAVE mit der **Saldenübernahme zum 01.07.2024** (`belegart = 'EB'`, Belegnr. `UEB-…`, enthält auch die Erfolgskonten des 1. Halbjahres). Für Salden je Geschäftsjahr immer **nach `geschaeftsjahr` filtern** und die EB-Buchungen mitnehmen. Debitoren/Kreditoren stehen als `personenkonto` auf den Sammelkonten 1200/3300. Löhne/Gehälter kommen als Sammelbuchung aus dem Lohnprogramm. Bestandsveränderungen werden nur zum Jahresende (Inventur) gebucht.
11. **Bankkonten**: 1800 Nordwest Handelsbank (Hauptkonto), 1810 Ems-Weser Volksbank (Lohn und Steuern; einige Kunden überweisen noch dorthin), 1820 Festgeld. Nicht zuordenbare Zahlungen liegen auf 1370 (Status „ungeklärt").
12. **Lager** ist im Export vereinfacht: Mengenbewegungen ohne Bewertung, Bestände und Werte nur zu Stichtagen (`lagerbestand_stichtag`). Bewegungsart `UE` = Bestandsübernahme aus Kolibri.
13. **Eingangsrechnungen**: Die Belege selbst liegen im DMS ArchivPlus (`archivplus_id`). Freigabegrenzen: bis 1.000 € Sachbearbeitung, bis 10.000 € Abteilungsleitung, darüber Geschäftsführung. Zahlungsläufe dienstags und freitags; Energie, Telefon, Leasing und Versicherungen per Lastschrift.
14. **Mahnwesen**: Mahnlauf mittwochs, Stufen 1–3. Mahngebühren (5 €/10 €) werden nur im Schreiben ausgewiesen und nicht als Forderung gebucht.
15. **Bekannter Fehler WAVE-1187** (beim Hersteller gemeldet 11/2024, Fix angekündigt für Release 7.2): Wird bei einer Teillieferung der Lieferschein storniert und neu erfasst, bleibt `auftrag.status` auf `teilgeliefert`, obwohl alle Positionen geliefert und fakturiert sind. Stornierte Lieferscheine haben Nummern `LSJJ-9xxxx`. **Offene Auftragsbestände deshalb bitte über `auftrag_position` (menge − menge_geliefert) rechnen, nicht über den Kopfstatus.**
16. Die Zahlungsbedingungen wurden bei der Umstellung per Mappingtabelle übernommen; bei Abweichungen gilt der Vertrag mit dem Kunden.

## Ansprechpartner

Fragen zum Export: Slavko Kraus / Anette Klapp (ERP-Betreuung), Fachfragen Buchhaltung: Petra Kötter, Controlling: Lena Hagedorn.
