# All-Hands Meeting – 07 September 2023  

**Host:** Jonas Albrecht  
**Notes:** Heinz Margraf (Customer Success Manager)  
**Attendance:** 38 / 38 (in-office & remote)  
**Absent:** –  

---  

## Agenda  

1. Incident INC-2023-09 – PDF report time-outs (sev 3)  
2. Upcoming release 3.6 – Spare parts module  
3. Team off-site (21-22 September) – Roadmap & team building  
4. Voßkamp account – joint roadmap (VOSS-Control 3 & Connect)  
5. Hiring plan post-Series A  
6. New joiner – Phillip Newman (Mobile Engineer)  

---  

### 1. Incident INC-2023-09 – PDF reports time-out for large tenants (sev 3)  

* The issue was identified on 5 September. Large tenants experienced a timeout when generating PDF reports.  
* Root-cause analysis is still in progress; the engineering team has isolated the query bottleneck in the reporting service.  
* A hot-fix was deployed on 6 September; affected customers have been notified and are now able to download reports, albeit with a slightly longer generation time for the biggest datasets.  
* Follow-up: a performance-optimisation ticket has been created in **Dealbook CRM** and will be addressed in the next sprint.  

### 2. Release 3.6 – Spare parts module (scheduled 24 October)  

* Target: deliver a fully integrated spare-parts catalogue, ordering workflow and stock-level alerts.  
* Product owners: Lena Weber (Product) & Markus Köhler (Engineering).  
* Current status: UI mock-ups approved, backend API scaffolding completed in **Gitea**.  
* QA plan: two internal test cycles (mid-October & early-November) before the public rollout.  

### 3. Team off-site – 21 – 22 September (near Leipzig)  

* Two-day event focusing on roadmap alignment and team building.  
* Activities: collaborative roadmap workshop, “escape-room” style problem-solving, and a short hike in the surrounding countryside.  
* Logistics: travel reimbursed via **Dealbook CRM**, accommodation booked at the local conference centre.  
* Action: each department to submit a one-page “biggest challenge & opportunity” brief by 13 September (to be uploaded to the **Handbook wiki**).  

### 4. Voßkamp – our largest reference customer  

* Ongoing joint roadmap work on **VOSS-Control 3** and **Connect** integration.  
* Recent demo (19 September) received positive feedback on the new asset-tracking widgets.  
* Next step: schedule a technical deep-dive with Voßkamp’s IT lead in early October; invitation to be sent via **Dealbook CRM**.  

### 5. Hiring plan after Series A  

* Goal: add ~10 new roles across Engineering, Customer Success, and Sales within the next 12 months.  
* Current open positions (as of this month):  
  * 2 × Backend Engineers  
  * 1 × Data Analyst  
  * 2 × Customer Success Specialists  
  * 1 × Sales Development Rep  
  * 1 × Product Designer  
* Recruitment will be coordinated through the internal **Handbook wiki** recruiting board; hiring managers to update status weekly.  

### 6. New joiner – Phillip Newman  

* Joined as Mobile Engineer (Leipzig) on 12 August 2023.  
* First sprint contribution: refactored the offline sync layer for the field-service app.  
* Team feedback: “Phillip has hit the ground running – great to have his mobile expertise on board.”  

---  

## Q&A  

| Question (by) | Question | Answer |
|---|---|---|
| **Anna Schmidt** | When will the performance ticket for the PDF incident be closed? | It is slated for the sprint ending 30 September; we expect a permanent fix then. |
| **Jens Bauer** | Will the spare-parts module be available in all regions at launch? | Yes, the backend is multi-region ready; any localisation tweaks will follow the initial release. |
| **Lena Weber** | How can we contribute ideas for the off-site roadmap brief? | Drop your one-pager into the “Off-site-Prep” folder on the **Handbook wiki** by 13 September. |
| **Markus Köhler** | Are there plans to expand the PDF reporting limits for large tenants? | The upcoming optimisation ticket includes raising the timeout threshold and adding async processing for very large jobs. |

---  

## Action Items  

| Owner | Action | Due |
|---|---|---|
| Engineering lead (Markus Köhler) | Finalise performance optimisation ticket for PDF reports | 30 Sep 2023 |
| Product team (Lena Weber) | Publish UI mock-ups for spare-parts module in **Gitea** | 15 Oct 2023 |
| HR (Sofia Neumann) | Post open roles to external job boards and update **Handbook wiki** recruiting board | Ongoing |
| All department heads | Submit “biggest challenge & opportunity” brief for off-site | 13 Sep 2023 |
| Customer Success (Heinz Margraf) | Send technical deep-dive invite to Voßkamp IT lead | Early Oct 2023 |

---  

**Company numbers (re-stated):** ARR ≈ €2.16 M; 111 customers (as of September 2023).  

*Prepared by Heinz Margraf, Customer Success Manager – Wartio GmbH*
