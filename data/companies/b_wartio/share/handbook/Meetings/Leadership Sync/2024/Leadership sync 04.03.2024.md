# Leadership Sync – Monday, 04 March 2024  

**Attendees**: Jonas Albrecht (CEO), Mira Okafor (CTO), Katrin Seidel (COO/Finance), Tobias Lang (Eng Mgr), Sofia Marquardt (Head of Product), Hannah Brückner (Support Lead), Daniel Voigt (Head of Sales)  

---

### 1. Release 4.0 (Feb 13) – new permission model & SSO (OIDC)  
- Roll-out completed on schedule.  
- No further action required.

### 2. Incident INC-2024-02 (Feb 15) – permission errors post-upgrade (Sev 2)  
- Root cause identified as a mismatch between legacy role assignments and the new site-scoped model.  
- **Decision:** Deploy a one-click migration script to align existing roles. *(Owner: Mira Okafor)*  
- **Decision:** Communicate the fix and a short “what you need to know” note to all affected customers within 48 h. *(Owner: Hannah Brückner)*  

### 3. Support – new issue template in public tracker (Mar 1)  
- Template live; includes tenant, version, device, steps.  
- Early feedback positive; reduces back-and-forth on basic details.

### 4. Ongoing Support Load  
- High volume of incomplete reports; manual triage of support@-mails still required.  
- **Decision:** Pilot an automated email-parser to pre-populate the tracker fields; evaluate after two weeks. *(Owner: Hannah Brückner)*  
- **Decision:** Require all inbound tickets to use the new template; route non-compliant mails to a “needs info” queue. *(Owner: Sofia Marquardt)*  

### 5. Hiring Plan Post-Series A  
- Target: ~10 new roles across Engineering, Customer Success, and Sales over the next 12 months.  
- Engineering: 5 devs (frontend, backend, infra).  
- Customer Success: 3 CSMs to reduce churn risk.  
- Sales: 2 AE/SDR hires to expand pipeline.  
- **Decision:** Finalise job descriptions by end of March; open postings on Gitea and Dealbook CRM. *(Owner: Katrin Seidel)*  

### 6. Recurring Items  

- **Pipeline & Renewals** – Qualitative update: ARR ≈ €2.42 M, 123 customers. Renewals on track; focus on upsell in Q2. *(Owner: Daniel Voigt)*  
- **Engineering Status & Incidents** – No new high-severity incidents since INC-2024-02. Ongoing monitoring via Grafana dashboards. *(Owner: Tobias Lang)*  
- **Customer Escalations** – No critical escalations; continue proactive outreach to at-risk accounts. *(Owner: Hannah Brückner)*  
- **Cash & Budget** – Current burn aligns with forecast; Series A proceeds expected Q2. No budget revisions needed now. *(Owner: Katrin Seidel)*  

---

**Next sync:** Monday, 01 April 2024.
