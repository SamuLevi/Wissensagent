**Wartio GmbH – All-Hands Meeting Notes**  
**Date:** Thursday, 03 July 2025  
**Host:** Jonas Albrecht  

---

### Agenda  

1. Summer Party 2025 – logistics & RSVP  
2. Voßkamp partnership – roadmap for VOSS-Control 3 & Connect  
3. Hiring & onboarding – latest status  
4. Recent events – Security leadership & incident recap  
5. People updates – new joiners  
6. Kudos & Q&A  

---

## 1. Summer Party 2025 (04 July 2025)

* The party will be held on the company terrace, weather-permitting, from 18:00-22:00.  
* Catering: local food trucks (vegetarian, vegan, and meat options) plus a soft-drink bar.  
* RSVP deadline: **Monday, 07 July** via the Handbook wiki event page.  
* Budget: covered by the 2025 employee-engagement fund; no extra cost to individuals.  

*Action:* Jonas to upload the final vendor list to the Handbook by end of day.

---

## 2. Voßkamp – Joint Roadmap * Voßkamp remains our largest reference customer (≈ 30 % of ARR).  
* Two roadmap items were highlighted:  
  * **VOSS-Control 3** – core UI overhaul, expected GA Q4 2025.  
  * **Connect** – new API gateway for real-time device telemetry; beta rollout planned for **Oct 2025**.  
* Product team (Laura & Tim) will host a bi-weekly sync with Voßkamp’s product lead; next sync **08 July** (virtual).  

*Action:* Laura to circulate the updated roadmap slide deck to all attendees by 05 July.

---

## 3. Hiring & Onboarding * Current headcount: **28 present / 40 total** (12 vacant positions).  
* Open roles: 2 Backend Engineers, 1 Frontend Engineer, 1 Customer Success Specialist, 1 Data Analyst, 1 UX Designer.  
* Onboarding pipeline: 3 candidates in final interview stage (Leipzig office).  
* Remote onboarding checklist has been refreshed in the Handbook; Jonas reminded managers to assign a “buddy” for each new hire within the first week.  

*Action:* HR to publish the updated “buddy” list by 06 July.

---

## 4. Recent Events

### a) Security Leadership – Elif Yıldız  

* On **02 June 2025**, Elif Yıldız officially started as Head of Security.  
* She has already begun the security-awareness sprint (phishing simulations, MFA rollout).  

### b) Incident INC-2025-05 (Webhook delay)  

* Occurred on **29 May 2025** – severity 3.  
* Symptom: occasional delays in outbound webhook deliveries to external partners.  
* Root cause: throttling on a shared Gitea instance (identified by the Ops team).  
* Resolution: increased rate limits and added monitoring alerts in Grafana.  
* No customer impact beyond minor latency; all SLA targets were met.  

*Action:* Ops to add a post-mortem summary to the Handbook (due 10 July).

---

## 5. People Updates – New Joiners

| Name | Role | Location | Start Date |
|------|------|----------|------------|
| **Fryderyk Karkut** | Backend Engineer | Leipzig | 26 July 2025 |

* Fryderyk will be part of the backend squad working on the VOSS-Control 3 micro-services.  
* A welcome lunch is planned for **30 July** (in-office); remote teammates invited to join via Teams.

*Action:* Team leads to add Fryderyk to relevant Gitea repos and Dealbook CRM accounts by 24 July.

---

## 6. Kudos

* **Mira Okafor** (though absent today) was praised for her rapid prototype of the new onboarding video series.  
* **Daniel Voigt** received thanks for stepping up during the webhook incident and coordinating the Grafana dashboard update.  

---

## 7. Q&A  

| Question (by) | Question | Answer |
|----------------|----------|--------|
| **Laura Müller** | *When will the API rate-limit increase be reflected in Grafana dashboards?* | The new limits are already live; dashboards will show updated metrics from **07 July** after the next scrape cycle. |
| **Tomás García** | *Will the summer party have a backup indoor venue if it rains?* | Yes – the main conference hall is booked as a contingency; food trucks will be moved inside. |
| **Sofia Petrov** | *Are there any plans to expand the security team beyond Elif’s leadership?* | A junior security analyst position is slated to open in Q4 2025 to support Elif’s initiatives. |
| **Lars Becker** | *How can we help with the Voßkamp beta rollout for Connect?* | The product team will share a testing guide; volunteers from CS and Support can sign up on the Handbook page. |

---

## Action Items Summary  

| Owner | Item | Due |
|-------|------|-----|
| Jonas Albrecht | Upload final vendor list for summer party to Handbook | 03 July (EOD) |
| Laura Schmidt | Distribute updated Voßkamp roadmap deck | 05 July |
| HR (Anna Klein) | Publish “buddy” list for new hires | 06 July |
| Ops Team (Markus) | Add webhook incident post-mortem to Handbook | 10 July |
| Team Leads | Add Fryderyk Karkut to Gitea repos & Dealbook CRM | 24 July |
| All Employees | RSVP to summer party | 07 July |

---  

*Prepared by Michael Costa, Customer Success Manager – 03 July 2025*
