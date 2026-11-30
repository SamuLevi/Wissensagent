**Wartio All-Hands – Meeting Notes**  
**Date:** Thursday, 02 May 2024  
**Host:** Jonas Albrecht  
**Notes:** Hannah Brückner  

---

## Agenda  

1. Company numbers – ARR & customer base  
2. Product updates – Release 4.2  
3. Upcoming event – IFAT Munich (13-17 May)  
4. Ongoing projects – VOSS-Control 3 & Connect roadmap (Voßkamp)  
5. ISO 27001 certification preparation  
6. Personnel changes – Selmin Akdeniz departure  
7. Kudos & Q&A  

---

### 1. Company numbers  
- **ARR:** ~ €2.54 M (as of this month)  
- **Customers:** 127 active accounts  

The figures are stable compared with last month; no immediate action required other than keeping the numbers on the internal dashboard (Grafana) up-to-date.

---

### 2. Product update – Release 4.2 (planned 07 May 2024)  
- **Reporting v2** – new UI, filter presets, and drill-down charts.  
- **CSV export** – bulk export for all report types, selectable columns, and UTF-8 encoding.  

Jonas confirmed the release branch is merged in Gitea and the CI pipeline has passed all tests. QA will run the final regression on 06 May; documentation will be updated in the Handbook wiki by the product team on 05 May.

---

### 3. IFAT Munich – 13-17 May 2024  
- Joint booth with **Voßkamp** in Hall A2 (stand A2-45).  
- Booth design is finalised; marketing assets are stored in the Handbook wiki under *Events/IFAT-2024*.  
- Logistics: shipping of demo units scheduled for 08 May; on-site support will be provided by Jonas, Mira (remote), and two engineers from the field team.  

The team is asked to circulate any last-minute material requests by 05 May.

---

### 4. Ongoing – Voßkamp roadmap (VOSS-Control 3 & Connect)  
- Voßkamp remains our largest reference customer.  
- Joint roadmap items:  
  * **VOSS-Control 3** – new device management module, beta testing to start early June.  
  * **Connect** – API extensions for real-time telemetry, documentation draft ready in Dealbook CRM.  

Product and customer success will coordinate a bi-weekly sync (next on 10 May) to keep the roadmap aligned.

---

### 5. ISO 27001 project  
- **Policies:** Drafts for Access Control, Incident Management, and Data Retention are in the Handbook wiki (review pending).  
- **Risk register:** Updated last week; three new items added from the recent penetration test (see Grafana security dashboard).  
- **Internal audit:** Scheduled for the week of 20 May, to be completed before the external certification audit in late May.  

All departments should finalize any open evidence files by 12 May.

---

### 6. Personnel – Selmin Akdeniz (Account Executive)  
- **Last day:** 10 May 2024.  
- Selmin will hand over her accounts (including the top-10 tier) to Michael Costa (who is currently on leave) and will document the status in Dealbook CRM by 08 May.  
- A farewell coffee will be organised in the office kitchen on 09 May; remote participants are invited via Teams.

---

### 7. Kudos  
- **Katrin Seidel** (though absent) was praised for her rapid turnaround on the new onboarding guide.  
- **William Macedo** received thanks for the smooth migration of the staging environment to the new cloud region.  

---

## Q&A  

| Questioner | Question | Answer |
|------------|----------|--------|
| **Jonas Albrecht** | Will the CSV export support custom delimiters? | The first version will use a fixed comma delimiter. A request for custom delimiters has been logged in the product backlog for the next minor release. |
| **Mira Okafor** | How will we handle support tickets for the new reporting UI before the official release? | All tickets will be routed to the “Beta-Release” queue in Dealbook CRM and tagged *R4.2-Beta*. The product team will triage them daily. |
| **Katrin Seidel** | Do we have a contingency plan if the booth shipment is delayed? | Yes – we have a backup set of demo tablets stored at the Leipzig office that can be shipped overnight if needed. |
| **William Macedo** | When will the ISO 27001 internal audit results be shared company-wide? | The summary report will be posted in the Handbook wiki by 25 May, after the audit team finalises the findings. |

---

## Action Items  

| Owner | Action | Due |
|-------|--------|-----|
| **Product Team** | Final QA run for Release 4.2 | 06 May |
| **Documentation Lead** | Update Handbook wiki with Release 4.2 notes | 05 May |
| **Marketing** | Publish IFAT booth details on internal channels | 04 May |
| **Logistics Coordinator** | Confirm shipment of demo units for IFAT | 08 May |
| **Customer Success** | Complete Selmin’s account handover in Dealbook CRM | 08 May |
| **ISO Lead** | Gather all evidence files for internal audit | 12 May |
| **HR** | Organise farewell coffee for Selmin (virtual link for remote) | 09 May |

*Next All-Hands:* Thursday, 09 May 2024 (agenda to be circulated by 05 May).
