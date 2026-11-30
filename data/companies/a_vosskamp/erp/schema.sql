-- WAVE ERP - Datenexport Voßkamp Pumpenwerk GmbH & Co. KG
-- Export-Schema für PostgreSQL (>= 13). Erstellt von der IT (S. Kraus) für das Projekt 'KI-Prozessautomatisierung' (WS 2026/27).
-- Hinweis: Fremdschlüssel sind am Ende nur als Kommentar bzw. NOT VALID angelegt, weil migrierte Altdaten (Kolibri) nicht vollständig referenzierbar sind.

CREATE SCHEMA IF NOT EXISTS wave;
SET search_path TO wave;

DROP TABLE IF EXISTS mitarbeiter CASCADE;
CREATE TABLE mitarbeiter (
    personal_nr varchar(6),
    kuerzel varchar(10),
    name varchar(80),
    abteilung varchar(4),
    team varchar(40),
    funktion varchar(80),
    standort varchar(10),
    vertriebsgebiet varchar(12),
    email varchar(80),
    telefon varchar(30),
    eintritt date,
    austritt date,
    PRIMARY KEY (personal_nr)
);
COMMENT ON TABLE mitarbeiter IS 'Benutzer/Mitarbeiter (Auszug aus Personalstamm, nur ERP-relevante Felder)';
COMMENT ON COLUMN mitarbeiter.personal_nr IS 'Personalnummer';
COMMENT ON COLUMN mitarbeiter.kuerzel IS 'ERP-Benutzerkürzel';
COMMENT ON COLUMN mitarbeiter.name IS 'Name';
COMMENT ON COLUMN mitarbeiter.abteilung IS 'Abteilungskürzel';
COMMENT ON COLUMN mitarbeiter.team IS 'Team';
COMMENT ON COLUMN mitarbeiter.funktion IS 'Funktion';
COMMENT ON COLUMN mitarbeiter.standort IS 'Standort';
COMMENT ON COLUMN mitarbeiter.vertriebsgebiet IS 'Vertriebsgebiet (nur Vertrieb)';

DROP TABLE IF EXISTS vertriebsgebiet CASCADE;
CREATE TABLE vertriebsgebiet (
    gebiet varchar(12),
    bezeichnung varchar(80),
    PRIMARY KEY (gebiet)
);
COMMENT ON TABLE vertriebsgebiet IS 'Vertriebsgebiete';

DROP TABLE IF EXISTS kostenstelle CASCADE;
CREATE TABLE kostenstelle (
    kostenstelle varchar(4),
    bezeichnung varchar(60),
    abteilung varchar(4),
    kolibri_kst varchar(2),
    PRIMARY KEY (kostenstelle)
);
COMMENT ON TABLE kostenstelle IS 'Kostenstellen (vierstellig; Kolibri hatte zweistellige KST)';
COMMENT ON COLUMN kostenstelle.kolibri_kst IS 'alte KST';

DROP TABLE IF EXISTS kostentraeger CASCADE;
CREATE TABLE kostentraeger (
    kostentraeger varchar(8),
    bezeichnung varchar(60),
    PRIMARY KEY (kostentraeger)
);
COMMENT ON TABLE kostentraeger IS 'Kostenträger (Produktlinien) für Erlöse';

DROP TABLE IF EXISTS sachkonto CASCADE;
CREATE TABLE sachkonto (
    konto varchar(4),
    bezeichnung varchar(100),
    kontotyp char(1),
    PRIMARY KEY (konto)
);
COMMENT ON TABLE sachkonto IS 'Sachkonten (SKR04, Auszug der bebuchten Konten)';
COMMENT ON COLUMN sachkonto.kontotyp IS 'A=Aktiv P=Passiv E=Ertrag K=Aufwand S=Saldenvortrag';

DROP TABLE IF EXISTS zahlungsbedingung CASCADE;
CREATE TABLE zahlungsbedingung (
    zb_code varchar(4),
    text varchar(80),
    netto_tage int,
    skonto_tage int,
    skonto_pct numeric(5,2),
    art char(1),
    kolibri_code varchar(4),
    PRIMARY KEY (zb_code)
);
COMMENT ON TABLE zahlungsbedingung IS 'Zahlungsbedingungen Debitoren (ZB..) und Kreditoren (LZ..)';
COMMENT ON COLUMN zahlungsbedingung.art IS 'D=Debitor K=Kreditor';

DROP TABLE IF EXISTS rabattgruppe CASCADE;
CREATE TABLE rabattgruppe (
    rabattgruppe varchar(4),
    bezeichnung varchar(40),
    rabatt_pct numeric(5,2),
    PRIMARY KEY (rabattgruppe)
);
COMMENT ON TABLE rabattgruppe IS 'Standard-Rabattgruppen auf Listenpreis';

DROP TABLE IF EXISTS kunde CASCADE;
CREATE TABLE kunde (
    kunden_nr varchar(6),
    alt_kunden_nr varchar(8),
    name1 varchar(60),
    name2 varchar(60),
    strasse varchar(60),
    plz varchar(10),
    ort varchar(60),
    land char(2),
    ust_idnr varchar(20),
    telefon varchar(30),
    email varchar(80),
    kundengruppe varchar(4),
    rabattgruppe varchar(4),
    zb_code varchar(4),
    vertriebsgebiet varchar(12),
    vertreter_pnr varchar(6),
    innendienst_pnr varchar(6),
    key_account boolean,
    kreditlimit numeric(12,2),
    waehrung char(3),
    sprache char(2),
    incoterm varchar(12),
    iban varchar(34),
    bic varchar(11),
    bank varchar(60),
    liefersperre boolean,
    status varchar(10),
    kunde_seit date,
    angelegt_am date,
    angelegt_von varchar(10),
    bemerkung varchar(200),
    PRIMARY KEY (kunden_nr)
);
COMMENT ON TABLE kunde IS 'Kundenstamm (Debitoren). Migrierte Kunden tragen die Kolibri-Nummer in alt_kunden_nr.';
COMMENT ON COLUMN kunde.kunden_nr IS 'WAVE-Kundennummer (Debitorenkonto)';
COMMENT ON COLUMN kunde.alt_kunden_nr IS 'Kolibri-Nummer K-xxxxx';
COMMENT ON COLUMN kunde.vertreter_pnr IS 'zuständiger Außendienst/KAM';
COMMENT ON COLUMN kunde.iban IS 'Bankverbindung des Kunden (für Zahlungszuordnung)';
COMMENT ON COLUMN kunde.kunde_seit IS 'lt. Altsystem';

DROP TABLE IF EXISTS kunde_adresse CASCADE;
CREATE TABLE kunde_adresse (
    adress_id varchar(12),
    kunden_nr varchar(6),
    adresstyp varchar(20),
    name1 varchar(60),
    name2 varchar(80),
    zusatz varchar(80),
    strasse varchar(60),
    plz varchar(10),
    ort varchar(60),
    land char(2),
    objekt varchar(80),
    gueltig_ab date,
    gueltig_bis date,
    PRIMARY KEY (adress_id)
);
COMMENT ON TABLE kunde_adresse IS 'Liefer-, Objekt- und Baustellenadressen der Kunden (adress_id = kunden_nr-lfd)';
COMMENT ON COLUMN kunde_adresse.objekt IS 'Objekt-/Bauvorhabenbezeichnung';

DROP TABLE IF EXISTS ansprechpartner CASCADE;
CREATE TABLE ansprechpartner (
    ap_id varchar(10),
    kunden_nr varchar(6),
    lieferanten_nr varchar(6),
    anrede varchar(10),
    titel varchar(20),
    vorname varchar(40),
    nachname varchar(60),
    funktion varchar(60),
    telefon varchar(30),
    email varchar(80),
    aktiv_ab date,
    aktiv_bis date,
    PRIMARY KEY (ap_id)
);
COMMENT ON TABLE ansprechpartner IS 'Ansprechpartner bei Kunden und Lieferanten';

DROP TABLE IF EXISTS rabattvereinbarung CASCADE;
CREATE TABLE rabattvereinbarung (
    vereinbarung_id varchar(8),
    kunden_nr varchar(6),
    bezug varchar(12),
    wert varchar(30),
    zusatzrabatt_pct numeric(5,2),
    gueltig_ab date,
    gueltig_bis date,
    bemerkung varchar(80),
    PRIMARY KEY (vereinbarung_id)
);
COMMENT ON TABLE rabattvereinbarung IS 'Kundenindividuelle Zusatzrabatte (zusätzlich zur Rabattgruppe, additiv auf Rabatt 1)';
COMMENT ON COLUMN rabattvereinbarung.bezug IS 'serie|kategorie';

DROP TABLE IF EXISTS lieferant CASCADE;
CREATE TABLE lieferant (
    lieferanten_nr varchar(6),
    name varchar(80),
    strasse varchar(60),
    plz varchar(10),
    ort varchar(60),
    land char(2),
    ust_idnr varchar(20),
    telefon varchar(30),
    email varchar(80),
    iban varchar(34),
    bic varchar(11),
    bank varchar(60),
    warengruppe varchar(40),
    zb_code varchar(4),
    einkaeufer_pnr varchar(6),
    rechnungsformat varchar(12),
    erechnung_seit date,
    status varchar(10),
    PRIMARY KEY (lieferanten_nr)
);
COMMENT ON TABLE lieferant IS 'Lieferantenstamm (Kreditoren); Nummern 1:1 aus Kolibri übernommen';
COMMENT ON COLUMN lieferant.rechnungsformat IS 'pdf|paper|zugferd|xrechnung';

DROP TABLE IF EXISTS artikel CASCADE;
CREATE TABLE artikel (
    artikel_nr varchar(20),
    alt_artikel_nr varchar(10),
    bezeichnung varchar(120),
    bezeichnung_en varchar(120),
    bezeichnung_fr varchar(120),
    artikelart varchar(3),
    serie varchar(6),
    warengruppe varchar(30),
    mengeneinheit varchar(6),
    lagerartikel boolean,
    seriennummernpflicht boolean,
    chargenpflicht boolean,
    lieferzeit_tage int,
    gewicht_kg numeric(9,1),
    nennweite_dn int,
    leistung_kw numeric(6,2),
    status varchar(30),
    nachfolger varchar(20),
    standardkosten numeric(12,2),
    haupt_lieferant varchar(6),
    bestellnr_lieferant varchar(20),
    PRIMARY KEY (artikel_nr)
);
COMMENT ON TABLE artikel IS 'Artikelstamm: Verkaufsartikel (FE/ET/DL), Einkaufsmaterial (RHB). Neue Nummern nur für Ersatzteile (alt: ET-xxxx)';
COMMENT ON COLUMN artikel.alt_artikel_nr IS 'Kolibri-Ersatzteilnummer';
COMMENT ON COLUMN artikel.artikelart IS 'FE Fertigerzeugnis, ET Ersatzteil, DL Dienstleistung/Nebenleistung, RHB Material';
COMMENT ON COLUMN artikel.standardkosten IS 'Herstellkosten/Einstandspreis 2026';

DROP TABLE IF EXISTS stueckliste CASCADE;
CREATE TABLE stueckliste (
    baugruppe varchar(20),
    pos int,
    komponente varchar(20),
    menge numeric(10,3),
    PRIMARY KEY (baugruppe, pos)
);
COMMENT ON TABLE stueckliste IS 'Vereinfachte Stücklisten (eine Ebene; Unterbaugruppen Pumpe/Steuerung bei Stationen und DEA als eigene Position)';

DROP TABLE IF EXISTS preisliste CASCADE;
CREATE TABLE preisliste (
    preisliste_id varchar(8),
    bezeichnung varchar(80),
    gueltig_ab date,
    gueltig_bis date,
    waehrung char(3),
    status varchar(12),
    PRIMARY KEY (preisliste_id)
);
COMMENT ON TABLE preisliste IS 'Preislisten. Preisänderung jeweils zum 01.01.; Dosiertechnik (VDS, ex Hellweg) mit eigener Liste';

DROP TABLE IF EXISTS preisliste_position CASCADE;
CREATE TABLE preisliste_position (
    preisliste_id varchar(8),
    artikel_nr varchar(20),
    preis numeric(12,2),
    einheit varchar(6),
    PRIMARY KEY (preisliste_id, artikel_nr)
);
COMMENT ON TABLE preisliste_position IS 'Listenpreise netto je Einheit';

DROP TABLE IF EXISTS ek_preis CASCADE;
CREATE TABLE ek_preis (
    artikel_nr varchar(20),
    lieferanten_nr varchar(6),
    gueltig_ab date,
    preis numeric(12,2),
    PRIMARY KEY (artikel_nr, gueltig_ab)
);
COMMENT ON TABLE ek_preis IS 'Einkaufspreise Material je Lieferant und Jahr';

DROP TABLE IF EXISTS angebot CASCADE;
CREATE TABLE angebot (
    angebot_nr varchar(16),
    version int,
    vorgaenger_nr varchar(16),
    angebotsdatum date,
    kunden_nr varchar(6),
    ansprechpartner_id varchar(10),
    vertreter_pnr varchar(6),
    bearbeiter_pnr varchar(6),
    techniker_pnr varchar(6),
    objekt varchar(80),
    anfragequelle varchar(20),
    gueltig_bis date,
    status varchar(12),
    status_datum date,
    verlustgrund varchar(40),
    netto_summe numeric(12,2),
    waehrung char(3),
    bemerkung varchar(200),
    erfasst_am timestamp,
    PRIMARY KEY (angebot_nr)
);
COMMENT ON TABLE angebot IS 'Angebote (ab 01.07.2024; offene Kolibri-Angebote wurden nicht migriert). Revisionen: angebot_nr mit Suffix -2/-3';
COMMENT ON COLUMN angebot.techniker_pnr IS 'Anwendungstechnik';
COMMENT ON COLUMN angebot.status IS 'offen|angenommen|abgelehnt|abgelaufen|ersetzt';
COMMENT ON COLUMN angebot.erfasst_am IS 'UTC!';

DROP TABLE IF EXISTS angebot_position CASCADE;
CREATE TABLE angebot_position (
    angebot_nr varchar(16),
    pos int,
    artikel_nr varchar(20),
    bezeichnung varchar(120),
    menge numeric(10,2),
    einheit varchar(6),
    listenpreis numeric(12,2),
    rabatt1_pct numeric(5,2),
    rabatt2_pct numeric(5,2),
    nettopreis numeric(12,2),
    positionswert numeric(12,2),
    PRIMARY KEY (angebot_nr, pos)
);
COMMENT ON TABLE angebot_position IS 'Angebotspositionen. nettopreis = listenpreis*(1-rabatt1)*(1-rabatt2)';
COMMENT ON COLUMN angebot_position.rabatt1_pct IS 'Kundenrabatt';
COMMENT ON COLUMN angebot_position.rabatt2_pct IS 'Sonder-/Projektrabatt';

DROP TABLE IF EXISTS auftrag CASCADE;
CREATE TABLE auftrag (
    auftrag_nr varchar(12),
    alt_auftrag_nr varchar(10),
    auftragsdatum date,
    kunden_nr varchar(6),
    angebot_nr varchar(16),
    alt_angebot_nr varchar(12),
    bestellnr_kunde varchar(40),
    ansprechpartner_id varchar(10),
    lieferadresse_id varchar(12),
    endkunde_nr varchar(6),
    objekt varchar(80),
    vertreter_pnr varchar(6),
    bearbeiter_pnr varchar(6),
    zb_code varchar(4),
    incoterm varchar(12),
    wunschtermin date,
    bestaetigter_termin date,
    ab_datum date,
    status varchar(14),
    netto_summe numeric(12,2),
    bemerkung varchar(200),
    storno_datum date,
    migriert boolean,
    erfasst_am timestamp,
    PRIMARY KEY (auftrag_nr)
);
COMMENT ON TABLE auftrag IS 'Kundenaufträge ab 01.07.2024 sowie bei Umstellung offene Kolibri-Aufträge (migriert=true, alt_auftrag_nr). Status siehe README (Bug WAVE-1187)';
COMMENT ON COLUMN auftrag.alt_angebot_nr IS 'Kolibri-Angebot (nur Text)';
COMMENT ON COLUMN auftrag.bestellnr_kunde IS 'Freitext';
COMMENT ON COLUMN auftrag.endkunde_nr IS 'Betreiber/Endkunde falls bekannt';
COMMENT ON COLUMN auftrag.ab_datum IS 'Datum Auftragsbestätigung';
COMMENT ON COLUMN auftrag.bemerkung IS 'Freitext';
COMMENT ON COLUMN auftrag.erfasst_am IS 'UTC!';

DROP TABLE IF EXISTS auftrag_position CASCADE;
CREATE TABLE auftrag_position (
    auftrag_nr varchar(12),
    pos int,
    artikel_nr varchar(20),
    bezeichnung varchar(120),
    menge numeric(10,2),
    einheit varchar(6),
    listenpreis numeric(12,2),
    rabatt1_pct numeric(5,2),
    rabatt2_pct numeric(5,2),
    nettopreis numeric(12,2),
    positionswert numeric(12,2),
    menge_geliefert numeric(10,2),
    menge_fakturiert numeric(10,2),
    PRIMARY KEY (auftrag_nr, pos)
);
COMMENT ON TABLE auftrag_position IS 'Auftragspositionen (Mengen geliefert/fakturiert inkl. evtl. Kolibri-Teillieferungen)';

DROP TABLE IF EXISTS lieferschein CASCADE;
CREATE TABLE lieferschein (
    lieferschein_nr varchar(12),
    auftrag_nr varchar(12),
    kunden_nr varchar(6),
    lieferdatum date,
    lieferadresse_id varchar(12),
    versandart varchar(30),
    packstuecke int,
    gewicht_kg numeric(9,1),
    bearbeiter_pnr varchar(6),
    status varchar(10),
    erfasst_am timestamp,
    PRIMARY KEY (lieferschein_nr)
);
COMMENT ON TABLE lieferschein IS 'Lieferscheine ab 01.07.2024';
COMMENT ON COLUMN lieferschein.erfasst_am IS 'UTC!';

DROP TABLE IF EXISTS lieferschein_position CASCADE;
CREATE TABLE lieferschein_position (
    lieferschein_nr varchar(12),
    pos int,
    auftrag_pos int,
    artikel_nr varchar(20),
    menge numeric(10,2),
    PRIMARY KEY (lieferschein_nr, pos)
);
COMMENT ON TABLE lieferschein_position IS '';

DROP TABLE IF EXISTS fertigungsauftrag CASCADE;
CREATE TABLE fertigungsauftrag (
    fa_nr varchar(12),
    artikel_nr varchar(20),
    menge int,
    startdatum date,
    fertigmeldung date,
    fa_art varchar(8),
    auftrag_nr varchar(12),
    standort varchar(8),
    kostenstelle varchar(4),
    verantwortlich_pnr varchar(6),
    status varchar(14),
    PRIMARY KEY (fa_nr)
);
COMMENT ON TABLE fertigungsauftrag IS 'Fertigungsaufträge ab 01.07.2024 (Fertigmeldung). Lager = Serienfertigung auf Lager, Auftrag = auftragsbezogen';

DROP TABLE IF EXISTS seriennummer CASCADE;
CREATE TABLE seriennummer (
    seriennr varchar(20),
    artikel_nr varchar(20),
    fa_nr varchar(12),
    produktionsdatum date,
    pruefdatum date,
    pruefer_pnr varchar(6),
    lieferschein_nr varchar(12),
    lieferdatum date,
    kunden_nr varchar(6),
    lieferadresse_id varchar(12),
    auftrag_nr varchar(12),
    uebergeordnete_seriennr varchar(20),
    connect_gateway_id varchar(12),
    status varchar(14),
    migriert boolean,
    PRIMARY KEY (seriennr)
);
COMMENT ON TABLE seriennummer IS 'Seriennummern Pumpen, Stationen, DEA, Steuerungen, Dosiertechnik. Aus Kolibri übernommen: Lieferungen ab 01.01.2023 (fa_nr dann Kolibri-FA)';
COMMENT ON COLUMN seriennummer.pruefdatum IS 'Prüffeld';
COMMENT ON COLUMN seriennummer.uebergeordnete_seriennr IS 'Einbau in Station/DEA';
COMMENT ON COLUMN seriennummer.connect_gateway_id IS 'Wartio Connect (Option VC3-OPT-CON)';

DROP TABLE IF EXISTS rechnung CASCADE;
CREATE TABLE rechnung (
    rechnungs_nr varchar(12),
    rechnungsart char(2),
    rechnungsdatum date,
    kunden_nr varchar(6),
    auftrag_nr varchar(12),
    lieferschein_nr varchar(12),
    bezug_rechnungs_nr varchar(12),
    storno_von varchar(12),
    grund varchar(60),
    zb_code varchar(4),
    faellig_am date,
    skonto_bis date,
    skonto_pct numeric(5,2),
    netto numeric(12,2),
    ust_satz numeric(5,2),
    ust numeric(12,2),
    brutto numeric(12,2),
    waehrung char(3),
    steuertext varchar(120),
    ust_idnr_kunde varchar(20),
    serviceauftrag varchar(12),
    wartungsvertrag_nr varchar(10),
    bearbeiter_pnr varchar(6),
    alt_rechnungs_nr varchar(10),
    erfasst_am timestamp,
    PRIMARY KEY (rechnungs_nr)
);
COMMENT ON TABLE rechnung IS 'Ausgangsrechnungen (RE), Anzahlungsrechnungen (AZ), Gutschriften (GS) ab 01.07.2024 sowie übernommene offene Posten aus Kolibri (AB)';
COMMENT ON COLUMN rechnung.rechnungsart IS 'RE|AZ|GS|AB';
COMMENT ON COLUMN rechnung.bezug_rechnungs_nr IS 'bei Gutschriften';
COMMENT ON COLUMN rechnung.serviceauftrag IS 'Wartio Work Order';
COMMENT ON COLUMN rechnung.alt_rechnungs_nr IS 'Kolibri-Belegnummer (nur AB)';
COMMENT ON COLUMN rechnung.erfasst_am IS 'UTC!';

DROP TABLE IF EXISTS rechnung_position CASCADE;
CREATE TABLE rechnung_position (
    rechnungs_nr varchar(12),
    pos int,
    artikel_nr varchar(20),
    bezeichnung varchar(200),
    menge numeric(10,2),
    einheit varchar(6),
    listenpreis numeric(12,2),
    rabatt1_pct numeric(5,2),
    rabatt2_pct numeric(5,2),
    nettopreis numeric(12,2),
    positionswert numeric(12,2),
    erloeskonto varchar(4),
    kostentraeger varchar(8),
    auftrag_pos int,
    PRIMARY KEY (rechnungs_nr, pos)
);
COMMENT ON TABLE rechnung_position IS 'Rechnungspositionen mit Erlöskonto und Kostenträger';

DROP TABLE IF EXISTS zahlungseingang CASCADE;
CREATE TABLE zahlungseingang (
    zahlung_nr varchar(12),
    valuta date,
    buchungsdatum date,
    bankkonto varchar(4),
    betrag numeric(12,2),
    kunden_nr varchar(6),
    zahler_name varchar(70),
    zahler_iban varchar(34),
    verwendungszweck varchar(140),
    art varchar(24),
    status varchar(22),
    PRIMARY KEY (zahlung_nr)
);
COMMENT ON TABLE zahlungseingang IS 'Zahlungseingänge lt. Kontoauszug (Bankimport), gebucht ab 01.07.2024. Negative Beträge = Rückzahlungen an Kunden';
COMMENT ON COLUMN zahlungseingang.bankkonto IS 'Sachkonto Bank';
COMMENT ON COLUMN zahlungseingang.zahler_name IS 'lt. Bank';

DROP TABLE IF EXISTS zahlung_zuordnung CASCADE;
CREATE TABLE zahlung_zuordnung (
    zuordnung_id int,
    zahlung_nr varchar(12),
    rechnungs_nr varchar(12),
    datum date,
    betrag numeric(12,2),
    skonto numeric(12,2),
    differenz numeric(12,2),
    differenz_art varchar(40),
    art varchar(24),
    PRIMARY KEY (zuordnung_id)
);
COMMENT ON TABLE zahlung_zuordnung IS 'Ausgleich offener Posten (Zahlung, Skonto, Differenzen, Verrechnung Gutschriften, Storno-Ausgleich, Ausbuchung)';
COMMENT ON COLUMN zahlung_zuordnung.zahlung_nr IS 'leer bei Ausgleich ohne Zahlung';

DROP TABLE IF EXISTS mahnlauf CASCADE;
CREATE TABLE mahnlauf (
    mahnlauf_nr varchar(10),
    datum date,
    bearbeiter_pnr varchar(6),
    anzahl_mahnungen int,
    summe_offen numeric(12,2),
    PRIMARY KEY (mahnlauf_nr)
);
COMMENT ON TABLE mahnlauf IS 'Mahnläufe (wöchentlich mittwochs)';

DROP TABLE IF EXISTS mahnung CASCADE;
CREATE TABLE mahnung (
    mahnung_id int,
    mahnlauf_nr varchar(10),
    kunden_nr varchar(6),
    mahnstufe int,
    mahngebuehr numeric(8,2),
    versand varchar(8),
    datum date,
    PRIMARY KEY (mahnung_id)
);
COMMENT ON TABLE mahnung IS 'Mahnschreiben je Kunde und Lauf. Gebühren werden nicht als Forderung gebucht (nur Ausweis im Schreiben)';

DROP TABLE IF EXISTS mahnung_position CASCADE;
CREATE TABLE mahnung_position (
    mahnung_id int,
    rechnungs_nr varchar(12),
    mahnstufe int,
    PRIMARY KEY (mahnung_id, rechnungs_nr)
);
COMMENT ON TABLE mahnung_position IS '';

DROP TABLE IF EXISTS wartungsvertrag CASCADE;
CREATE TABLE wartungsvertrag (
    vertrag_nr varchar(10),
    kunden_nr varchar(6),
    stufe varchar(2),
    beginn date,
    ende date,
    abrechnung varchar(40),
    rabatt_pct numeric(5,2),
    upgrade_ab date,
    upgrade_stufe varchar(2),
    kuendigungsgrund varchar(60),
    PRIMARY KEY (vertrag_nr)
);
COMMENT ON TABLE wartungsvertrag IS 'Wartungsverträge (Abrechnung jährlich im Voraus, Januar). Anlagen siehe wartungsvertrag_anlage (Wartio-Asset-IDs)';
COMMENT ON COLUMN wartungsvertrag.stufe IS 'B Basic, P Plus, PR Premium inkl. Connect';

DROP TABLE IF EXISTS wartungsvertrag_anlage CASCADE;
CREATE TABLE wartungsvertrag_anlage (
    vertrag_nr varchar(10),
    wartio_asset_id varchar(12),
    seriennr varchar(20),
    ab date,
    bis date,
    PRIMARY KEY (vertrag_nr, wartio_asset_id)
);
COMMENT ON TABLE wartungsvertrag_anlage IS '';

DROP TABLE IF EXISTS bestellung CASCADE;
CREATE TABLE bestellung (
    bestell_nr varchar(12),
    alt_bestell_nr varchar(10),
    bestelldatum date,
    lieferanten_nr varchar(6),
    einkaeufer_pnr varchar(6),
    bestellart varchar(16),
    wunschtermin date,
    ab_datum date,
    bestaetigter_termin date,
    status varchar(14),
    netto_summe numeric(12,2),
    kostenstelle varchar(4),
    bemerkung varchar(120),
    migriert boolean,
    erfasst_am timestamp,
    PRIMARY KEY (bestell_nr)
);
COMMENT ON TABLE bestellung IS 'Bestellungen ab 01.07.2024 und offene Kolibri-Bestellungen (migriert)';
COMMENT ON COLUMN bestellung.ab_datum IS 'Auftragsbestätigung Lieferant';
COMMENT ON COLUMN bestellung.erfasst_am IS 'UTC!';

DROP TABLE IF EXISTS bestellung_position CASCADE;
CREATE TABLE bestellung_position (
    bestell_nr varchar(12),
    pos int,
    artikel_nr varchar(20),
    bezeichnung varchar(120),
    menge numeric(10,3),
    einheit varchar(6),
    preis numeric(12,2),
    positionswert numeric(12,2),
    sachkonto varchar(4),
    menge_geliefert numeric(10,3),
    menge_berechnet numeric(10,3),
    PRIMARY KEY (bestell_nr, pos)
);
COMMENT ON TABLE bestellung_position IS '';
COMMENT ON COLUMN bestellung_position.artikel_nr IS 'leer bei Freitextpositionen';

DROP TABLE IF EXISTS wareneingang CASCADE;
CREATE TABLE wareneingang (
    we_nr varchar(12),
    bestell_nr varchar(12),
    lieferanten_nr varchar(6),
    eingangsdatum date,
    lieferschein_lieferant varchar(20),
    pruefer_pnr varchar(6),
    ruecklieferung_datum date,
    erfasst_am timestamp,
    PRIMARY KEY (we_nr)
);
COMMENT ON TABLE wareneingang IS 'Wareneingänge ab 01.07.2024';
COMMENT ON COLUMN wareneingang.erfasst_am IS 'UTC!';

DROP TABLE IF EXISTS wareneingang_position CASCADE;
CREATE TABLE wareneingang_position (
    we_nr varchar(12),
    pos int,
    bestell_pos int,
    artikel_nr varchar(20),
    menge numeric(10,3),
    einheit varchar(6),
    charge varchar(16),
    gesperrt_menge numeric(10,3),
    PRIMARY KEY (we_nr, pos)
);
COMMENT ON TABLE wareneingang_position IS '';
COMMENT ON COLUMN wareneingang_position.charge IS 'Lieferanten-Los bei chargenpflichtigem Material';
COMMENT ON COLUMN wareneingang_position.gesperrt_menge IS 'QS-Sperre/Rücklieferung';

DROP TABLE IF EXISTS eingangsrechnung CASCADE;
CREATE TABLE eingangsrechnung (
    er_nr varchar(12),
    lieferanten_nr varchar(6),
    rechnungsnr_lieferant varchar(30),
    rechnungsart char(2),
    rechnungsdatum date,
    eingangsdatum date,
    buchungsdatum date,
    erfasst_von_pnr varchar(6),
    bestell_nr varchar(12),
    we_nr varchar(12),
    netto numeric(12,2),
    ust numeric(12,2),
    brutto numeric(12,2),
    zb_code varchar(4),
    faellig_am date,
    skonto_bis date,
    skonto_pct numeric(5,2),
    freigabe_von_pnr varchar(6),
    freigabe_datum date,
    status varchar(12),
    dokumentformat varchar(10),
    archivplus_id varchar(20),
    lastschrift boolean,
    zahlung_nr varchar(12),
    bezahlt_am date,
    skonto_genutzt numeric(12,2),
    buchungstext varchar(120),
    bezug_er_nr varchar(12),
    alt_beleg_nr varchar(10),
    alt_we_nr varchar(10),
    PRIMARY KEY (er_nr)
);
COMMENT ON TABLE eingangsrechnung IS 'Eingangsrechnungen als gebuchte Belege (Rechnungsdokumente im DMS ArchivPlus). ab 01.07.2024 gebucht sowie offene Kolibri-Posten (AB)';
COMMENT ON COLUMN eingangsrechnung.er_nr IS 'interne Belegnummer';
COMMENT ON COLUMN eingangsrechnung.rechnungsart IS 'RE|GS|AB';
COMMENT ON COLUMN eingangsrechnung.alt_we_nr IS 'Kolibri-Wareneingang (vor Umstellung)';

DROP TABLE IF EXISTS eingangsrechnung_position CASCADE;
CREATE TABLE eingangsrechnung_position (
    er_nr varchar(12),
    pos int,
    artikel_nr varchar(20),
    bezeichnung varchar(200),
    menge numeric(10,3),
    preis numeric(12,2),
    betrag numeric(12,2),
    sachkonto varchar(4),
    kostenstelle varchar(4),
    bestell_pos int,
    we_nr varchar(12),
    PRIMARY KEY (er_nr, pos)
);
COMMENT ON TABLE eingangsrechnung_position IS 'Kontierung der Eingangsrechnung';

DROP TABLE IF EXISTS zahlungslauf CASCADE;
CREATE TABLE zahlungslauf (
    lauf_nr varchar(10),
    datum date,
    bearbeiter_pnr varchar(6),
    freigabe_pnr varchar(6),
    anzahl int,
    summe numeric(14,2),
    PRIMARY KEY (lauf_nr)
);
COMMENT ON TABLE zahlungslauf IS 'Zahlungsläufe Kreditoren (Di/Fr), SEPA-Datei an Bank';

DROP TABLE IF EXISTS zahlungsausgang CASCADE;
CREATE TABLE zahlungsausgang (
    zahlung_nr varchar(12),
    lauf_nr varchar(10),
    valuta date,
    betrag numeric(12,2),
    lieferanten_nr varchar(6),
    zahlart varchar(20),
    bankkonto varchar(4),
    PRIMARY KEY (zahlung_nr)
);
COMMENT ON TABLE zahlungsausgang IS 'Zahlungsausgänge an Lieferanten (Überweisung aus Zahlungslauf oder Lastschrift); valuta = Belastung Bankkonto';

DROP TABLE IF EXISTS zahlungsausgang_zuordnung CASCADE;
CREATE TABLE zahlungsausgang_zuordnung (
    zahlung_nr varchar(12),
    er_nr varchar(12),
    betrag numeric(12,2),
    skonto numeric(12,2),
    PRIMARY KEY (zahlung_nr, er_nr)
);
COMMENT ON TABLE zahlungsausgang_zuordnung IS '';

DROP TABLE IF EXISTS charge CASCADE;
CREATE TABLE charge (
    charge varchar(16),
    artikel_nr varchar(20),
    lieferanten_nr varchar(6),
    we_nr varchar(12),
    eingangsdatum date,
    menge numeric(10,3),
    PRIMARY KEY (charge, artikel_nr, we_nr)
);
COMMENT ON TABLE charge IS 'Chargen (Lieferantenlose) chargenpflichtiger Materialien ab 2023';
COMMENT ON COLUMN charge.we_nr IS 'WAVE-WE oder Kolibri-WE';

DROP TABLE IF EXISTS lagerbewegung CASCADE;
CREATE TABLE lagerbewegung (
    bewegung_id bigint,
    datum date,
    bewegungsart varchar(2),
    artikel_nr varchar(20),
    lagerort varchar(2),
    menge numeric(12,3),
    charge varchar(16),
    beleg_typ varchar(4),
    beleg_nr varchar(16),
    text varchar(80),
    PRIMARY KEY (bewegung_id)
);
COMMENT ON TABLE lagerbewegung IS 'Lagerbewegungen (vereinfacht) ab 01.07.2024. UE = Bestandsübernahme Kolibri. Typen: WE, RL, VE, FM, LA, SV, UM, VS, IN';
COMMENT ON COLUMN lagerbewegung.lagerort IS 'HL Hauptlager, FL Fertigwaren, SO Soest, SP Sperrlager';
COMMENT ON COLUMN lagerbewegung.menge IS '+ Zugang / - Abgang';

DROP TABLE IF EXISTS lagerbestand_stichtag CASCADE;
CREATE TABLE lagerbestand_stichtag (
    stichtag date,
    artikel_nr varchar(20),
    menge numeric(12,3),
    wert numeric(14,2),
    PRIMARY KEY (stichtag, artikel_nr)
);
COMMENT ON TABLE lagerbestand_stichtag IS 'Bestände und Werte zu Stichtagen (Inventur bzw. Monatsabschluss)';

DROP TABLE IF EXISTS fibu_buchung CASCADE;
CREATE TABLE fibu_buchung (
    buchungs_id bigint,
    geschaeftsjahr int,
    buchungsdatum date,
    belegdatum date,
    belegart varchar(3),
    belegnr varchar(20),
    buchungstext varchar(120),
    erfasst_von varchar(10),
    PRIMARY KEY (buchungs_id)
);
COMMENT ON TABLE fibu_buchung IS 'Buchungsjournal Kopf (Geschäftsjahr = Kalenderjahr; 2024 ab Saldenübernahme 01.07.2024). Salden je GJ inkl. EB-Buchungen bilden';

DROP TABLE IF EXISTS fibu_buchungszeile CASCADE;
CREATE TABLE fibu_buchungszeile (
    buchungs_id bigint,
    zeile int,
    konto varchar(4),
    soll numeric(14,2),
    haben numeric(14,2),
    kostenstelle varchar(4),
    kostentraeger varchar(8),
    personenkonto varchar(6),
    steuerschluessel varchar(3),
    PRIMARY KEY (buchungs_id, zeile)
);
COMMENT ON TABLE fibu_buchungszeile IS 'Buchungszeilen (Soll/Haben). personenkonto = Debitor (kunden_nr) bzw. Kreditor (lieferanten_nr) auf Sammelkonten 1200/3300';

-- Fremdschlüssel (NOT VALID: Altdaten werden nicht geprüft)
ALTER TABLE kunde_adresse ADD CONSTRAINT fk_kunde_adresse_kunden_nr_kunde FOREIGN KEY (kunden_nr) REFERENCES kunde NOT VALID;
ALTER TABLE ansprechpartner ADD CONSTRAINT fk_ansprechpartner_kunden_nr_kunde FOREIGN KEY (kunden_nr) REFERENCES kunde NOT VALID;
ALTER TABLE angebot ADD CONSTRAINT fk_angebot_kunden_nr_kunde FOREIGN KEY (kunden_nr) REFERENCES kunde NOT VALID;
ALTER TABLE auftrag ADD CONSTRAINT fk_auftrag_kunden_nr_kunde FOREIGN KEY (kunden_nr) REFERENCES kunde NOT VALID;
ALTER TABLE auftrag_position ADD CONSTRAINT fk_auftrag_position_auftrag_nr_auftrag FOREIGN KEY (auftrag_nr) REFERENCES auftrag NOT VALID;
ALTER TABLE angebot_position ADD CONSTRAINT fk_angebot_position_angebot_nr_angebot FOREIGN KEY (angebot_nr) REFERENCES angebot NOT VALID;
ALTER TABLE lieferschein ADD CONSTRAINT fk_lieferschein_auftrag_nr_auftrag FOREIGN KEY (auftrag_nr) REFERENCES auftrag NOT VALID;
ALTER TABLE lieferschein_position ADD CONSTRAINT fk_lieferschein_position_lieferschein_nr_lieferschein FOREIGN KEY (lieferschein_nr) REFERENCES lieferschein NOT VALID;
ALTER TABLE rechnung ADD CONSTRAINT fk_rechnung_kunden_nr_kunde FOREIGN KEY (kunden_nr) REFERENCES kunde NOT VALID;
ALTER TABLE rechnung_position ADD CONSTRAINT fk_rechnung_position_rechnungs_nr_rechnung FOREIGN KEY (rechnungs_nr) REFERENCES rechnung NOT VALID;
ALTER TABLE zahlung_zuordnung ADD CONSTRAINT fk_zahlung_zuordnung_rechnungs_nr_rechnung FOREIGN KEY (rechnungs_nr) REFERENCES rechnung NOT VALID;
ALTER TABLE bestellung ADD CONSTRAINT fk_bestellung_lieferanten_nr_lieferant FOREIGN KEY (lieferanten_nr) REFERENCES lieferant NOT VALID;
ALTER TABLE bestellung_position ADD CONSTRAINT fk_bestellung_position_bestell_nr_bestellung FOREIGN KEY (bestell_nr) REFERENCES bestellung NOT VALID;
ALTER TABLE wareneingang ADD CONSTRAINT fk_wareneingang_bestell_nr_bestellung FOREIGN KEY (bestell_nr) REFERENCES bestellung NOT VALID;
ALTER TABLE wareneingang_position ADD CONSTRAINT fk_wareneingang_position_we_nr_wareneingang FOREIGN KEY (we_nr) REFERENCES wareneingang NOT VALID;
ALTER TABLE eingangsrechnung ADD CONSTRAINT fk_eingangsrechnung_lieferanten_nr_lieferant FOREIGN KEY (lieferanten_nr) REFERENCES lieferant NOT VALID;
ALTER TABLE eingangsrechnung_position ADD CONSTRAINT fk_eingangsrechnung_position_er_nr_eingangsrechnung FOREIGN KEY (er_nr) REFERENCES eingangsrechnung NOT VALID;
ALTER TABLE zahlungsausgang_zuordnung ADD CONSTRAINT fk_zahlungsausgang_zuordnung_zahlung_nr_zahlungsausgang FOREIGN KEY (zahlung_nr) REFERENCES zahlungsausgang NOT VALID;
ALTER TABLE fibu_buchungszeile ADD CONSTRAINT fk_fibu_buchungszeile_buchungs_id_fibu_buchung FOREIGN KEY (buchungs_id) REFERENCES fibu_buchung NOT VALID;
ALTER TABLE fibu_buchungszeile ADD CONSTRAINT fk_fibu_buchungszeile_konto_sachkonto FOREIGN KEY (konto) REFERENCES sachkonto NOT VALID;
ALTER TABLE mahnung_position ADD CONSTRAINT fk_mahnung_position_mahnung_id_mahnung FOREIGN KEY (mahnung_id) REFERENCES mahnung NOT VALID;
ALTER TABLE mahnung ADD CONSTRAINT fk_mahnung_mahnlauf_nr_mahnlauf FOREIGN KEY (mahnlauf_nr) REFERENCES mahnlauf NOT VALID;
ALTER TABLE preisliste_position ADD CONSTRAINT fk_preisliste_position_preisliste_id_preisliste FOREIGN KEY (preisliste_id) REFERENCES preisliste NOT VALID;
ALTER TABLE seriennummer ADD CONSTRAINT fk_seriennummer_artikel_nr_artikel FOREIGN KEY (artikel_nr) REFERENCES artikel NOT VALID;
ALTER TABLE auftrag_position ADD CONSTRAINT fk_auftrag_position_artikel_nr_artikel FOREIGN KEY (artikel_nr) REFERENCES artikel NOT VALID;
ALTER TABLE wartungsvertrag ADD CONSTRAINT fk_wartungsvertrag_kunden_nr_kunde FOREIGN KEY (kunden_nr) REFERENCES kunde NOT VALID;

CREATE INDEX ON fibu_buchungszeile (konto);
CREATE INDEX ON fibu_buchungszeile (personenkonto);
CREATE INDEX ON rechnung (kunden_nr);
CREATE INDEX ON auftrag (kunden_nr);
CREATE INDEX ON seriennummer (artikel_nr);
CREATE INDEX ON lagerbewegung (artikel_nr, datum);
CREATE INDEX ON zahlung_zuordnung (rechnungs_nr);
CREATE INDEX ON eingangsrechnung (lieferanten_nr);
