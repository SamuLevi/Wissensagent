# Leadership Sync – 03 February 2026  

**Attendees**: Mira Okafor (CTO & Co-Founder), Tobias Lang (Engineering Manager), Sofia Marquardt (Head of Product), Hannah Brückner (Support Lead), Daniel Voigt (Head of Sales), Elif Yıldız (Head of Security)  

**Absent**: Jonas Albrecht, Katrin Seidel  

---

### 1. Incident INC-2026-01 (01-20-2026) – Customer-portal beta data leak  
- Two beta tenants briefly saw asset names belonging to a different tenant (Severity 2).  
- Data-protection assessment completed; GDPR-compliant customer notifications sent.  
- **Decision**: Add a “tenant-isolation” checklist to the release QA process (Owner: **Tobias Lang**).  

### 2. Upcoming Release 5.2 (10-02-2026) – Checklist-template marketplace & customer-portal beta  
- Product team confirmed marketplace UI is ready for beta rollout.  
- Security review of marketplace upload permissions scheduled for 05-02.  
- **Decision**: Enable beta for all existing customers on 12-02, with opt-out option (Owner: **Sofia Marquardt**).  

### 3. Support Load – Incomplete reports & manual triage  
- Hannah reports a growing backlog of support@ emails that are still being entered manually into the tracker.  
- Current “quick-filter” tags are insufficient for routing.  
- **Decision**: Pilot an automated email-to-tracker rule in Gitea for the next two weeks (Owner: **Hannah Brückner**).  

### 4. Customer Reactions – New pricing & end of Starter tier  
- Sales notes increasing churn-risk flags in the Customer Success churn-risk list.  
- Early feedback points to confusion around feature limits for former Starter users.  
- **Decision**: Draft a FAQ and a “migration-assist” outreach script; roll out to at-risk accounts by 20-02 (Owner: **Daniel Voigt**).  

### 5. Personnel Change – Sigrun Mentzel departure  
- Sigrun’s last day is 08-02. Transition plan includes hand-over of her pipeline to the senior AE pool.  
- **Decision**: Conduct a knowledge-transfer session on 06-02; re-allocate her open deals by 09-02 (Owner: **Daniel Voigt**).  

### 6. Recurring Items  
- **Pipeline & Renewals** – Qualitative update: ARR ~ €3.66 M, 172 customers; renewal rate stable but watch churn-risk list.  
- **Hiring** – Ongoing interviews for two senior engineers; aim for offers by end of month.  
- **Engineering Status & Incidents** – No new incidents since 20-01; focus on QA improvements per Decision 1.  
- **Customer Escalations** – No critical escalations reported this week.  
- **Cash & Budget** – Qualitative review: cash runway healthy; monitor impact of pricing change on ARR.  

---

**Next sync**: 10 March 2026 – review release 5.2 rollout metrics, support automation results, and churn-risk mitigation progress.
