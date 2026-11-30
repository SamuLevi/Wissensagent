# Leadership Sync – Monday 28 September 2026  

**Attendees**: Mira Okafor (CTO & Co-founder), Katrin Seidel (COO / Head of Finance), Tobias Lang (Engineering Manager), Hannah Brückner (Support Lead), Elif Yıldız (Head of Security)  

**Absent**: Jonas Albrecht, Sofia Marquardt, Daniel Voigt  

---

## 1. Release 5.5 (deployed 08 Sep)  
- CRA-prep completed: SBOM export and signed firmware images for WG-200 now in Gitea.  
- Gateway firmware 2.4 and Mobile app 4.3 are live; no open defects reported.  
- **Decision:** Continue using the same CI pipeline for the next minor release. *(Owner: Tobias Lang)*  

## 2. Cyber Resilience Act (effective 11 Sep)  
- Reporting obligation triggered for actively exploited vulnerabilities in gateway firmware.  
- Elif confirmed that the vulnerability tracker in Grafana is configured to flag “exploited” status.  
- **Decision:** Submit the first report by 15 Oct 2026. *(Owner: Elif Yıldız)*  

## 3. Incident INC-2026-09 (raised 22 Sep)  
- Elevated API 5xx errors observed after 5.5 rollout; classified Sev-3.  
- Root cause still under investigation; temporary throttling applied via Dealbook CRM middleware.  
- **Decision:** Post-mortem draft due 06 Oct; include mitigation steps in the next sprint backlog. *(Owner: Tobias Lang)*  

## 4. University AI-Agent Project (announced 15 Sep)  
- Two student groups will start work this winter semester on AI-agents for:  
  - Support triage (Hannah’s team)  
  - Lead qualification (Sales)  
  - Competitor monitoring (Marketing)  
  - Security review (Elif)  
  - Dependency maintenance (Engineering)  
  - Incident analysis (Support)  
- Access to anonymised data will be granted via the Handbook wiki.  
- **Decision:** Appoint a faculty liaison and define data-sharing agreement by 10 Oct. *(Owner: Katrin Seidel)*  

## 5. Starter Grandfathering (ends 30 Sep)  
- Remaining Starter customers must upgrade to Professional or churn.  
- Current pipeline shows ~12 accounts pending decision.  
- **Decision:** Send upgrade reminder emails this week; schedule follow-up calls for high-value prospects. *(Owner: Mira Okafor)*  

## 6. Voßkamp Reference Account - Joint roadmap for VOSS-Control 3 and Connect is progressing; next demo scheduled 05 Oct.  
- Marketing to update case study in the Handbook wiki.  

## Recurring Items  
- **Pipeline & Renewals:** Qualitative health good; focus on converting Starter upgrades.  
- **Hiring:** Open positions for Senior Backend Engineer and Security Analyst; interview pipeline at 60 % stage.  
- **Engineering Status & Incidents:** No new high-severity incidents; monitoring API health in Grafana dashboards.  
- **Customer Escalations:** One pending escalation from a mid-size client – support to resolve by 04 Oct.  
- **Cash & Budget:** ARR ≈ €4.10 M, 183 customers; cash runway unchanged, no major variances.  

---

**Next sync:** Monday 12 October 2026.
