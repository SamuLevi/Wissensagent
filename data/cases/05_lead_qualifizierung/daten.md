# Daten und Zugänge  

## CRM-Daten (Unternehmen **b_wartio**)  
| Verzeichnis | Enthaltene Dateien | Hinweis |
|-------------|-------------------|--------|
| `companies/b_wartio/crm/` | `README.txt`<br>`leads.csv`<br>`accounts.csv`<br>`contacts.csv`<br>`deals.csv`<br>`activities.csv`<br>`users.csv`<br>`form_submissions.jsonl`<br>`ifat_2024_badge_scans.csv`<br>`ifat_2026_badge_scans.csv`<br>`marketing_signups.csv` | – |
| `companies/b_wartio/mail/` | Export-Dateien der Postfächer:<br>`sales@wartio.example`<br>`info@wartio.example`<br>`daniel.voigt@wartio.example`<br>`lukas.pohl@wartio.example`<br>und weitere persönliche Vertriebs-Postfächer | – |
| `companies/b_wartio/share/sales/` | Vertriebsunterlagen:<br>`ICP` (Ideal Customer Profile)<br>`Playbook`<br>`Bewertungsbogen`<br>`Messe-Notizen`<br>`Win/Loss-Review`<br>`Partnerregeln` | – |

## Öffentliche Web-Daten  
- **Interessenten-Websites**: `world/web/<domain>/` (jeweils ein Ordner pro Domain)  
- **Registerportal**: `world/register/`  
  - `index.csv` (Übersicht aller Einträge)  
  - `eintraege/` (Einzelne Register-Einträge als Dateien)  

## Produkt- und Unternehmensdokumentation  
- **Produktdokumentation**: `companies/b_wartio/docs_site/`  
- **Unternehmens-Website**: `companies/b_wartio/web/`  

## Aktuelle und zukünftige Lead-Daten  
- Neue Leads, die ab dem **01.10.2026** generiert werden, stehen im gleichen Format wie die bestehenden CSV- und JSONL-Dateien zur Verfügung. Sie werden während des laufenden Semesters in das Verzeichnis `companies/b_wartio/crm/` eingepflegt.  

## Datenschutzhinweis  
Alle personenbezogenen Daten, die in den genannten Dateien (z. B. `contacts.csv`, `users.csv`, `form_submissions.jsonl` und E-Mail-Exports) enthalten sind, dürfen ausschließlich für die Zwecke dieses Projekts verwendet werden. Eine Weitergabe an Dritte oder eine Nutzung außerhalb des definierten Projektumfangs ist nicht gestattet.  

---  

**Zugriff**: Die genannten Pfade sind über das interne Netzlaufwerk des Unternehmens erreichbar. Berechtigungen wurden bereits für alle Projektmitglieder eingerichtet.  

*(Stand: 01.10.2026 – keine Qualitäts- oder Fehlermeldungen enthalten)*
