# Wartio All-Hands – 05 June 2025  

**Host:** Jonas Albrecht  
**Participants:** 38 / 40 (office + remote) – see attendance sheet  
**Absent:** Kevin Lorenz, Michael Costa  

---

## Agenda  

1. Product update – Release 4.8 & API v2 rollout  
2. Incident review – webhook delivery delays (INC-2025-05)  
3. People news – welcome Elif Yıldız, farewell Mireia Somoza  
4. Customer spotlight – Voßkamp roadmap collaboration  
5. Upcoming events – Summer party (07 July)  
6. Open Q&A  

---

### 1. Product update – Release 4.8 (deployed 27 May)  

* API v2 is now live with webhook support and pagination.  
* API v1 is officially deprecated; we will sunset it on **31 Dec 2026** – developers should migrate now.  
* Documentation has been updated in the Handbook wiki; the Gitea repo contains migration scripts.  

**Kudos:** The backend squad (Lars, Priya, and Marco) delivered the feature two weeks ahead of schedule.  

---

### 2. Incident review – webhook deliveries delayed (INC-2025-05)  

* **Severity 3** incident on **29 May** caused up-to-15 min delays in webhook payloads.  
* Root cause was a temporary overload on the Grafana-monitored queue; the issue self-resolved after scaling the worker pool.  
* No customer impact reported beyond minor latency; all SLA metrics remained within limits.  

**Action taken:** Added an alert on queue length to pre-empt similar spikes.  

---

### 3. People news  

| Name | Role | Status | Notes |
|------|------|--------|-------|
| **Elif Yıldız** | Head of Security (SEC, Leipzig) | Joined **01 Jun** | Will lead the upcoming security hardening sprint; introduced to the team via a short “security 101” session. |
| **Mireia Somoza** | People & Office Manager | Left **20 May** | Thank you for the excellent office culture work; we wish her the best in her next adventure. |

* Jonas will be covering People-related admin tasks until a permanent replacement is hired.  

---

### 4. Customer spotlight – Voßkamp  

* Voßkamp remains our largest reference customer.  
* Joint roadmap items: **VOSS-Control 3** (next-gen device management) and **Connect** (API-first integration).  
* Technical liaison (Thomas from Voßkamp) will attend the next product sync on **12 June** to finalise feature prioritisation.  

---

### 5. Upcoming events  

* **Summer Party 2025** – scheduled for **04 July** at the Leipzig Riverside venue.  
  * Budget approved in the Q2 finance review; catering will include a vegan option.  
  * Volunteers needed for setup and photo-documentation – please sign up on the Handbook events page.  

---

## Q&A  

| Question (by) | Question | Answer |
|----------------|----------|--------|
| **Anna K.** (Support) | When will the API v1 deprecation notice be sent to customers? | A reminder email will go out next week, followed by a quarterly reminder until the 31 Dec deadline. |
| **Lars M.** (Backend) | Are we planning any further scaling of the webhook workers? | Yes – a permanent 20 % capacity buffer will be added in the next sprint (target 15 June). |
| **Sofia Marquardt** (Product) | How does the Voßkamp roadmap affect our Q3 release planning? | VOSS-Control 3 is slated for a beta in early Q3; Connect will be feature-flagged in the same release. |
| **Jonas Albrecht** (CTO) | Will there be a dedicated security training for the dev team? | Elif will run a “Secure Coding Basics” workshop on **22 June** – invites will be sent via Dealbook CRM. |

---

## Action Items  

| Owner | Item | Due |
|-------|------|-----|
| **Jonas Albrecht** | Send API v1 deprecation reminder email | 08 June |
| **Elif Yıldız** | Prepare security workshop agenda | 15 June |
| **Product Team** | Update release roadmap with VOSS-Control 3 & Connect milestones | 12 June |
| **HR (temporary)** | Publish volunteer sign-up for Summer party | 10 June |
| **Grafana Ops** | Verify new webhook queue alert thresholds | 14 June |

---  

**Company numbers (as of June 2025):**  
* ARR: **€3.26 M**  
* Customers: **157**  

*Next All-Hands:* Thursday, 03 August 2025.  

---
