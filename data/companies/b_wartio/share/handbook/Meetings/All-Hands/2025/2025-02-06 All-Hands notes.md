# Wartio All-Hands – 06 February 2025  

**Host:** Jonas Albrecht  
**Notes:** Débora Soares  
**Attendance:** 37 / 38 (office & remote) – Mariusz Möchlichen absent  

---

## Agenda  

1. Company numbers – ARR & customers (recurring)  
2. Product updates & recent releases  
3. Incident review – INC-2025-01  
4. Support workload & triage process  
5. Voßkamp reference & joint roadmap  
6. New joiner – Lilla Scotto  
7. Kudos & Q&A  

---

### 1. Company numbers  
- **ARR:** ≈ €3.06 M (stable month-over-month)  
- **Customers:** 149 active accounts  

No changes to report; the numbers will be reflected in the next dashboard update on Grafana.

---

### 2. Product updates & recent releases  

**Release 4.6 (21 Jan 2025)** – Delivered offline-sync v2 with a queued-retry mechanism and mobile app 3.4. The new sync logic is now the default for all new installations.  

**Feedback:** Early adopters have reported smoother background uploads, especially on spotty networks. No further action required at this stage.

---

### 3. Incident review – INC-2025-01  

- **Date:** 28 Jan 2025  
- **Severity:** 3  
- **Issue:** Mobile sync conflicts overwrote checklist answers.  

**Root cause** (as communicated by the incident post-mortem): a race condition in the sync conflict-resolution code introduced in v4.6.  

**Resolution:** A hot-fix was rolled out on 30 Jan 2025; affected customers received an automatic update.  

**Follow-up:** QA team will add a regression test for checklist data integrity in the next sprint.

---

### 4. Support load & triage  

- **Current state:** A growing number of incomplete support reports are arriving at **support@wartio.example**.  
- **Pain point:** Manual triage into the internal tracker (Gitea) is time-consuming and creates bottlene-cks.  

**Discussion points:**  
- Proposal to enforce a short template for incoming emails (mandatory fields: customer, product version, steps to reproduce).  
- Consider a lightweight front-end form on the Handbook wiki for customers to submit issues directly, reducing email noise.  

---

### 5. Voßkamp reference & joint roadmap  

- **Status:** Voßkamp remains our largest reference customer.  
- **Roadmap items:**  
  - **VOSS-Control 3** – planned beta in Q2 2025, focusing on enhanced analytics dashboards.  
  - **Connect** – integration layer for third-party IoT devices; early prototype demo scheduled for end of March.  

**Next step:** Align engineering sprint goals with Voßkamp’s product-owner to lock in delivery dates.

---

### 6. New joiner – Lilla Scotto  

- **Role:** Backend Engineer (Remote) – starts 23 Feb 2025.  
- **Team:** Will join the backend squad working on sync services and the upcoming VOSS-Control 3 features.  

A brief welcome was extended by Jonas; Lilla will receive onboarding access to Gitea, Dealbook CRM, and the Handbook wiki during her first week.

---

### 7. Kudos  

- **Jonas Albrecht** – for steering the release cadence and keeping the team focused on quality.  
- **Support team** – for handling the increased ticket volume with patience and clear communication to customers.  

---

## Q&A  

| Question | Asked by | Answer |
|----------|----------|--------|
| **When will the new support-ticket template be mandatory for customers?** | **Jonas Albrecht** | We’ll roll out the template in the next release cycle (mid-March). An announcement will be sent via Dealbook CRM and the Handbook wiki. |
| **Will the regression test for checklist integrity be part of the next sprint backlog?** | **Lilla Scotto** | Yes, the QA lead added it to the sprint backlog for the week starting 4 March. |
| **How can we track the impact of the Voßkamp roadmap items on our ARR?** | **Jonas Albrecht** | We’ll add a dedicated Grafana panel that links Voßkamp-specific feature adoption metrics to ARR trends, to be ready by the end of Q1. |
| **Is there a plan to automate the triage of support emails?** | **Jonas Albrecht** | A proof-of-concept using a simple rule-based parser is being built in the backend repo; target pilot in April. |

---

## Action Items  

| Owner | Action | Due |
|-------|--------|-----|
| **Support Lead** | Publish the mandatory support-ticket template and update the Handbook wiki with the new form link. | 15 Mar 2025 |
| **QA Lead** | Add regression test for checklist data integrity to the sprint backlog. | 04 Mar 2025 |
| **Backend Squad (incl. Lilla)** | Begin work on VOSS-Control 3 analytics dashboards, aligned with Voßkamp’s roadmap. | 31 Mar 2025 |
| **Product Owner (Voßkamp)** | Confirm beta dates for VOSS-Control 3 and schedule the Connect prototype demo. | 20 Mar 2025 |
| **Engineering Ops** | Deploy the rule-based email triage prototype to a staging environment. | 30 Apr 2025 |

---  

*Prepared by Débora Soares, Support Engineer – Wartio GmbH*
