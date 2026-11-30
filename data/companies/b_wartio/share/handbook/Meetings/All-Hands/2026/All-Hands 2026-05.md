# All-Hands Meeting – 07 May 2026  
**Host:** Jonas Albrecht  
**Participants:** 32 / 40 (office + remote)  

---

## Agenda  

1. Company snapshot – ARR & customers  
2. Milestones & recent events  
3. Product roadmap – upcoming release 5.4  
4. People updates – new joiner  
5. Off-site preview – 2027 planning & CRA readiness  
6. Kudos & recognitions  
7. Q&A  

---

### 1. Company snapshot  

- **ARR:** ~ €3.83 M (current month)  
- **Customers:** 177 active accounts  

Both figures were reiterated from the latest data in the Handbook wiki and will be refreshed in the next quarterly review.

### 2. Milestones & recent events  

| Date | Event | Status |
|------|-------|--------|
| 12 Apr 2026 | **Wartio turns 10** – celebration party on 17 Apr | Completed – great turnout, thanks to the organising committee. |
| 13 Apr 2026 | **External penetration test** launched | Completed – testing phase finished on 4 May. |
| 04 May 2026 | **IFAT Munich** (4-7 May) – joint booth with Voßkamp | Completed – team reported strong leads; photos uploaded to the Handbook. |
| 04 May 2026 | **Pen-test report** received | Completed – findings have been logged in the Security board and are being tracked. |

### 3. Product roadmap – Release 5.4 (planned 16 Jun 2026)  

- **Predictive-maintenance hints** – rule-based suggestions that surface in the UI when certain sensor patterns are detected.  
- **SAML integration** – single-sign-on support for enterprise customers, configurable via the admin console.  

The release train is on schedule; the feature team is finalising UI polish in Gitea, and QA has started regression runs in Grafana dashboards.

### 4. People updates  

- **Gabriele Pezzali** joins as Customer Success Manager (Leipzig) effective **07 May 2026**.  
  - Gabriele will be shadowing existing CS reps this week and will take ownership of the “Mid-Market” segment from 15 May.  
- No leavers to report this month.

### 5. Off-site preview – 18 Jun 2026  

- **Focus:** 2027 strategic planning and CRA (Customer-Ready-Architecture) readiness.  
- All product, engineering, and CS leads will present a brief outlook (max 5 min) before the full-day workshop.  
- Remote participants will join via the dedicated Gitea-linked video room; a summary will be posted in the Handbook afterwards.

### 6. Kudos  

- **Jonas Albrecht** – excellent coordination of the IFAT booth; the lead capture rate was 22 % above target.  
- **Lena Schreiber** (Engineering) – quick turnaround on the critical bug reported by the Munich demo team.  
- **Tomás Ortega** (CS) – received a thank-you note from a customer for proactive maintenance-hint rollout during the pilot.

### 7. Q&A  

| Question | Asked by | Answer |
|----------|----------|--------|
| *Will the SAML integration be available for all existing tenants or only new ones?* | **Marta Klein** | The initial rollout (16 Jun) will be opt-in for all existing tenants via the admin settings. We’ll enable it by default for new customers from Q3 2026. |
| *How are we prioritising the pen-test findings?* | **Sebastian Müller** | Security has classified them into three tiers. Tier 1 (critical) fixes are scheduled for the 5.4 hot-fix in early July; Tier 2 will be addressed in the next sprint; Tier 3 are monitoring items. |
| *What is the expected impact of the predictive-maintenance hints on our support tickets?* | **Anna Weber** | Early pilot data (from three beta customers) shows a 15 % reduction in “unexpected failure” tickets. We’ll monitor the KPI after release and adjust the rule set accordingly. |
| *Will the off-site include a session on budgeting for 2027?* | **Jörg Fischer** | Yes – Finance will present a high-level budget framework at 10 am, followed by department breakout discussions. |

---

## Action Items  

| Owner | Item | Due |
|-------|------|-----|
| **Jonas Albrecht** | Upload IFAT photos and lead summary to the Handbook wiki | 09 May |
| **Security Lead (Karin Hoffmann)** | Finalise Tier 1 remediation tickets and link them to the upcoming 5.4 release | 14 Jun |
| **Product Team** | Publish SAML configuration guide in the Handbook (include screenshots) | 15 Jun |
| **Gabriele Pezzali** | Schedule introductory meetings with the Mid-Market accounts | 12 May |
| **All leads** | Submit 2027 planning slide (max 5 min) to the off-site shared folder | 04 Jun |
| **HR** | Send welcome package to Gabriele and update the employee directory | 08 May |

*Prepared by:* **Jennifer Gonzalez** – Product Manager, Wartio GmbH.
