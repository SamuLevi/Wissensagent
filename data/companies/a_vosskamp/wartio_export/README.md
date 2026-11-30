# Wartio – Export Mandant Voßkamp (Service)

Export aus Wartio (Reporting v2, CSV-Export), Mandant `vosskamp.wartio.example`, erstellt am 30.09.2026 von der Serviceleitung (J. Brockschmidt) mit Unterstützung der IT.

| Datei | Inhalt |
|---|---|
| `sites.csv` | Standorte (Pumpwerke, Kläranlagen, Werke, …). `customer_ref` = WAVE-Kundennummer des Betreibers bzw. Auftraggebers, `customer_ref_legacy` = alte Kolibri-Nummer (nicht überall gepflegt). Standorte „Endkunde unbekannt" = Lieferungen über den Großhandel. |
| `assets.csv` | Anlagenregister: Stationen/DEA mit Unteranlagen (Pumpen, Steuerung; `parent_asset_id`), Einzelpumpen, Steuerungen, Dosiertechnik. Altbestand 1998–2022 aus der Serviceliste übernommen (2021/22, teils lückenhaft), Hellweg-Anlagen 02/2023 importiert. Lieferungen ab 07/2024 kommen automatisch über die ERP-Schnittstelle, Lieferungen 01/2023–06/2024 wurden im September 2024 nachträglich importiert. |
| `work_orders.csv` | Serviceaufträge ab 01.01.2023 (Typen: Wartung, Störung, Reparatur, Inbetriebnahme, Feldmaßnahme). `error_code` = Fehlercode VOSS-Control, `billing` = Abrechnungsart, `erp_invoice` = Rechnungsnummer im ERP. `tech_note` = Kurznotiz aus der App, `tech_report` = ausführlicher Technikerbericht (nur wenn in der App erfasst). |
| `work_order_parts.csv` | verbaute Teile je Auftrag (Artikelnummern WAVE) |
| `work_order_time.csv` | Zeitbuchungen der Techniker (Fahrt/Arbeit) |
| `connect_alarms.csv` | Alarmereignisse Wartio Connect (VOSS-Control 3 mit Gateway, seit 04/2023). Nur Ereignisse, keine Messreihen. `source = cloud` = von der Plattform erzeugt (z. B. E50 „keine Verbindung"). |
| `maintenance_plans.csv` | Wartungspläne aus den Wartungsverträgen (Vertragsnummer = WAVE `wartungsvertrag`) |
| `users.csv` | Wartio-Benutzer (Personalnummer = WAVE `mitarbeiter.personal_nr`) |

Zeitstempel ISO 8601 mit Zeitzone (Europe/Berlin). Status-Werte: `planned`, `done`, `done_unbilled`, `invoiced`, `cancelled`.
