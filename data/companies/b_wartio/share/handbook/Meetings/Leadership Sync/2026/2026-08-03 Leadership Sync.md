# Leadership Sync – Monday, 03 August 2026  

**Attendees** – Katrin Seidel (COO/Finance), Tobias Lang (Engineering Mgr), Sofia Marquardt (Product Lead), Hannah Brückner (Support Lead), Daniel Voigt (Sales Lead), Elif Yıldız (Security Lead)  

**Absent** – Jonas Albrecht, Mira Okafor  

---

### 1. Incident INC-2026-07 (07 Sept 2026) – alarm notifications not sent (sev 2)  
- Root cause confirmed: mis-configured alert routing in Grafana after the July 5 patch.  
- Fix deployed on 07-Sep, monitoring added to the Handbook wiki.  
- **Decision:** Add a post-release verification checklist for all alert-related components. *(Owner: Tobias Lang)*  

### 2. Release 5.5 – upcoming (08 Sept 2026)  
- CRA preparation: SBOM export and signed firmware images for WG-200 are ready for QA.  
- Gateway firmware 2.4 and mobile app 4.3 on track for the 08-Sep cut-over.  
- **Decision:** Freeze non-critical backend changes from 01 Sept to ensure a clean release. *(Owner: Sofia Marquardt)*  

### 3. Cyber Resilience Act – upcoming reporting (11 Sept 2026)  
- New obligation: actively exploited vulnerabilities in gateway firmware must be reported.  
- Elif to draft the initial reporting template; legal review scheduled for 04 Sept.  
- **Decision:** Align the CRA reporting deadline with the 08-Sept release to avoid duplicate effort. *(Owner: Elif Yıldız)*  

### 4. Pricing changes & end of Starter tier – ongoing  
- Customer Success flagged increased churn risk among small-business accounts; list updated in Dealbook CRM.  
- Daniel to prioritize outreach to at-risk accounts and propose migration incentives.  
- **Decision:** Pilot a 30-day “Starter-plus” extension for the top 5 churn-risk customers. *(Owner: Daniel Voigt)*  

### 5. Voßkamp – largest reference customer – joint roadmap  
- VOSS-Control 3 prototype demo scheduled for 15 Sept; Connect integration demo for 22 Sept.  
- Sofia to capture feedback in the Handbook wiki and align engineering backlog.  
- **Decision:** Allocate one dedicated sprint (09-Sep – 15-Sep) to address Voßkamp-specific integration bugs. *(Owner: Tobias Lang)*  

### 6. New hire – Nurşan Şensoy (Backend Engineer, Remote) – started 16 July 2026  
- On-boarding completed; assigned to the SBOM export task for Release 5.5.  
- **Decision:** Pair Nurşan with senior backend engineer for knowledge transfer on our Gitea CI pipeline. *(Owner: Tobias Lang)*  

### 7. Recurring items  
- **Pipeline & renewals:** Qualitative update – ARR ≈ €3.99 M, 180 customers; renewal rate steady, focus on upsell to VOSS-Control 3.  
- **Hiring:** Open positions for Front-end and Security; interview pipeline at 60 % completion.  
- **Engineering status & incidents:** No new sev 1 incidents; monitoring dashboards refreshed.  
- **Customer escalations:** Ongoing – see Customer Success churn-risk list.  
- **Cash & budget:** Current cash runway 14 months; budget revision pending Q4 forecast.  

---

**Next sync:** Monday, 17 August 2026.
