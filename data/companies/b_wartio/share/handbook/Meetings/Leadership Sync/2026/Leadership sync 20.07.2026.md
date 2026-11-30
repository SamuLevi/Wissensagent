# Leadership Sync – Monday, 20 July 2026  

**Attendees** – Tobias Lang (Eng Mgr), Sofia Marquardt (Head of Product), Hannah Brückner (Support Lead), Daniel Voigt (Head of Sales)  

**Absent** – Jonas Albrecht, Mira Okafor, Katrin Seidel, Elif Yıldız  

---

### 1. Incident INC-2026-07 (07-09) – Alarm notifications not sent (sev 2)  
- Root cause identified in Gitea commit `f3c9b2` – notification dispatcher timeout.  
- Fix deployed to gateway firmware 2.4 on 07-12; monitoring added in Grafana.  
- **Decision:** Add a post-release verification step for notification paths (Owner: Tobias).  

### 2. Summer Party 2026 (03-07) – Recap  
- Attendance ~30 Wartio staff, informal feedback positive.  
- Budget stayed within the planned €2 k limit. No follow-up actions required.  

### 3. Upcoming Release 5.5 (08-09) – CRA preparation  
- **SBOM export** and **signed firmware images** for WG-200 ready for QA.  
- Gateway firmware 2.4 to be bundled with SBOM; mobile app 4.3 to include version metadata.  
- **Decision:** Lock feature freeze for CRA items on 08-08 (Owner: Sofia).  

### 4. Cyber Resilience Act (11-09) – Reporting obligations  
- New requirement: actively exploited vulnerabilities in gateway firmware must be reported.  
- **Decision:** Create a compliance checklist in the Handbook wiki and assign a quarterly review (Owner: Sofia).  

### 5. Voßkamp – Largest reference customer  
- Joint roadmap: **VOSS-Control 3** (new UI, edge analytics) and **Connect** (API gateway).  
- Current milestone: prototype demo scheduled for 08-15.  
- **Decision:** Prepare a joint-marketing brief for Q4 launch (Owner: Daniel).  

### 6. New hire – Nurşan Şensoy (Backend Engineer, Remote)  
- Start date 16-07; onboarding via Dealbook CRM and internal wiki.  
- **Decision:** Assign mentor (Owner: Tobias).  

### 7. Recurring items  

- **Pipeline & renewals** – Qualitative review: renewal rate stable at ~85 %; focus on upsell to Voßkamp.  
- **Hiring** – Open positions: Front-end (2), QA (1). Target interview rounds by end of August.  
- **Engineering status & incidents** – No critical incidents since 07-09; continue weekly health-check in Grafana.  
- **Customer escalations** – Hannah to monitor any post-release tickets for gateway 2.4.  
- **Cash & budget** – ARR ≈ €3.97 M, 180 customers. Budget review pending for Q4; qualitative note: maintain runway through controlled hiring.  

---

**Next sync:** Monday, 17 August 2026.
