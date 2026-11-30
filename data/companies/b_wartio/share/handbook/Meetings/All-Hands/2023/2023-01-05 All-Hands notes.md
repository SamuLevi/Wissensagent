# All-Hands Meeting – 05 January 2023  

**Host:** Mira Okafor  
**Participants:** 30 of 34 (in-office & remote)  
**Absent:** Jonas Albrecht, Kevin Lorenz, Marta Kowalczyk, Eberhardt Stey  
**Notes:** Chelo Puig  

---

## Agenda  

1. Product update – upcoming Release 3.0  
2. Hiring & onboarding status  
3. Support load & process improvement  
4. New joiner announcement  
5. Kudos & Q&A  

---

## 1. Product update – Release 3.0 (planned 17 Jan 2023)  

- **New asset register** – a consolidated view of all customer-installed equipment, searchable by tag, location and lifecycle stage.  
- **Checklists v2** – richer step-by-step flows, ability to attach files, and conditional branching for complex field-service tasks.  
- UI mock-ups have been pushed to the **Handbook wiki**; the dev team is finalising the API endpoints in **Gitea**.  
- No blockers reported; QA will start on 14 Jan to align with the go-live date.  

---

## 2. Hiring & onboarding  

- We are at **34 employees** total; the current headcount is 30 present, 4 absent.  
- Two senior engineers are in their final interview rounds (expected start mid-February).  
- Onboarding checklist has been updated to include a “first-day Grafana dashboard tour”.  
- Existing mentors (Lena, Marco) are pairing with new hires for the first two weeks; feedback loops are captured in **Dealbook CRM**.  

---

## 3. Support load  

- The **support@** inbox is receiving a growing number of incomplete reports.  
- Current triage is manual: the support team copies mail content into the internal tracker, which creates latency.  
- Proposal: create a simple form linked from the support page to enforce required fields (device ID, error code, steps taken).  
- A pilot will run for two weeks; the results will be reviewed in the next All-Hands.  

---

## 4. New joiner – Musafet Türk  

- Musafet joins us as **Product Designer (PROD, Leipzig)** on **14 Jan 2023**.  
- She will be working on the upcoming Release 3.0 UI and the next iteration of the asset register.  
- A welcome coffee will be scheduled for the week of her start, and a short intro will be added to the next **Handbook wiki** update.  

---

## 5. Kudos  

- **Lena** – thanks for stepping up on the emergency patch last week; the issue was resolved within hours.  
- **Marco** – great job on the new Grafana alert that catches spikes in API latency.  

---

## Q&A  

| Question | Asker | Answer |
|---|---|---|
| Will the new asset register be retro-compatible with data from the old system? | **Sofia** | Yes. The migration script will map existing fields to the new schema; we’ll keep the legacy view accessible for 90 days after launch. |
| How will the checklists v2 handle offline usage in the field? | **Thomas** | Checklists are cached locally in the mobile client; any edits made offline sync automatically when the device reconnects. |
| Is there a timeline for expanding the support team given the current load? | **Anna** | We have two open positions for Support Specialists; interviews are scheduled for early February, aiming for a start before the end of Q1. |
| Will Musafet be involved in the design of the new support form? | **Lukas** | Absolutely. Musafet will lead the UX of the form and work with the support lead to ensure it captures all necessary data. |

---

## Action items  

| Owner | Action | Due |
|---|---|---|
| **Mira** | Publish the final Release 3.0 UI mock-ups on the Handbook wiki. | 12 Jan |
| **Lena** & **Marco** | Run the two-week support-form pilot and collect metrics. | 28 Jan |
| **HR** (led by **Claudia**) | Send out interview invitations for the two senior engineer roles. | 10 Jan |
| **Musafet** | Draft the first version of the support-form wireframe. | 20 Jan |
| **Chelo** | Update the onboarding checklist with the Grafana dashboard tour and share with mentors. | 15 Jan |

---  

*Company numbers (ARR ≈ €1.85 M, 96 customers) remain unchanged and will be reiterated in the next quarterly update.*
