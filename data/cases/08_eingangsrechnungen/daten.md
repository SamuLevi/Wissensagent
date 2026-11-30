# Daten und Zugänge – Fall 08

| Was | Wo |
|---|---|
| Rechnungseingang per E-Mail (Anhänge = Rechnungsdokumente) | `companies/a_vosskamp/mail/eml/rechnungseingang@vosskamp-pumpen.example/` (Ordner INBOX und Erledigt/<Monat>), weitere Postfächer in `companies/a_vosskamp/mail/eml/` |
| ArchivPlus DMS: alle seit 01/2025 eingegangenen Rechnungsdokumente (PDF, Scans, XRechnung-/ZUGFeRD-XML) mit Index | `companies/a_vosskamp/archivplus/Eingangsrechnungen/<Jahr>/<Jahr-Monat>/`, Index `ArchivPlus_Index_Eingangsrechnungen.csv` |
| WAVE ERP (ab 07/2024): Lieferanten, Bestellungen, Wareneingänge, gebuchte Eingangsrechnungen, Zahlungsläufe, Sachkonten, Kostenstellen | `companies/a_vosskamp/erp/` (Schema `schema.sql`, Tabellen als CSV, Ladeskript, README) |
| Kolibri ERP (bis 06/2024) | `companies/a_vosskamp/erp/kolibri_legacy/` |
| Freigaberichtlinie, Kontierungsleitfaden | `companies/a_vosskamp/share/S/Finanzen/Kreditoren/Richtlinien/` |
| Prüfliste von Frau Brinkmann | `companies/a_vosskamp/share/S/Finanzen/Kreditoren/Brinkmann/` |
| Preisvereinbarungen 2026 | `companies/a_vosskamp/share/S/Einkauf/Preisvereinbarungen/2026/` |
| Freigabegrenzen (Firmenstammblatt) | `cases/_firmen/vosskamp.md` |

Stand der Daten: 30.09.2026. Rechnungen, die bis dahin eingegangen, aber noch nicht gebucht sind, bilden den offenen Rechnungseingang
(375 Dokumente). Neue Rechnungen ab Oktober 2026 werden während des Semesters nachgeliefert.
