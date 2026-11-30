## All-Hands Meeting – 04 May 2023  
**Host:** Jonas Albrecht  

**Participants:** 33 of 35 (office & remote) – see attendance sheet  
**Absent:** Tobias Lang, Demiriz Akar  
**Notes taken by:** Michael Costa (Customer Success Manager)  

---

### Agenda  
1. Review of recent incidents & post-mortems  
2. New legal requirement – time-tracking for all staff  
3. Deutschlandticket subsidy update  
4. Support load & triage process  
5. Hiring & onboarding status  
6. People changes (joiners & leavers)  
7. Kudos & open Q&A  

---

## 1. Incident Review – INC-2023-04  
*Connect ingest lag after GA launch (Sev 2)* – already closed on 19 Apr 2023.  
- Post-mortem documented in the **Handbook** (section *Incidents > 2023*).  
- Root cause: temporary bottleneck in the ingest pipeline; fixed with a config tweak and added monitoring in **Grafana**.  
- No customer-impact beyond the brief delay; all SLAs met.  

**Action:** Update the incident checklist in the Handbook to include “verify ingest queue length after any GA release”.

---

## 2. Time-Tracking for All Employees  
Effective 02 May 2023 we rolled out the legal time-tracking requirement for Germany.  
- Employees now log weekly hours in the HR tool (simple “start-end” entries, no project breakdown needed).  
- Jonas will send a short reminder next week with a link to the quick-start guide.  

**Action:** HR to audit compliance by 31 May 2023 and report any gaps.

---

## 3. Deutschlandticket Subsidy  
From 01 May 2023 Wartio subsidises €25 per month per employee for the Deutschlandticket.  
- Finance will add the line item to the monthly payroll run.  
- Employees should submit a copy of their ticket receipt to **finance@wartio.example** to receive reimbursement.  

**Action:** Finance to confirm the first reimbursement batch by 15 May 2023.

---

## 4. Support Load & Manual Triage  
- We continue to receive many incomplete support reports via **support@wartio.example**.  
- Current process: manual triage into **Dealbook CRM**; this adds ~2 h/day of overhead for the support team.  

**Proposed short-term fix:**  
1. Publish a one-page “How to submit a complete support request” in the **Handbook**.  
2. Add a template link to the auto-reply on the support mailbox.  

**Action:** Jonas to coordinate with the support lead (Miriam Schulz) to roll out the template by 12 May 2023.

---

## 5. Hiring & Onboarding  
- Ongoing recruitment for a Front-end Engineer and a Sales Ops Analyst.  
- Interviews this week: three candidates for Front-end, two for Sales Ops.  
- Onboarding checklist in **Gitea** has been refreshed; new hires will receive a “First-Day” wiki page in the **Handbook**.  

**Action:** Recruiter (Sofia Klein) to share interview feedback by 09 May 2023.

---

## 6. People Changes  

| Name | Role | Start / End | Location |
|------|------|-------------|----------|
| **Ralf-Peter Krause** | Backend Engineer | 23 Apr 2023 – present | Remote |
| **Еріка Твердохліб** | Account Executive (GTM) | 28 May 2023 – present | Leipzig |
| **Lara Costa** | People & Office Manager | – | Leipzig (left 12 Apr 2023) |

- Welcome Ralf-Peter! He’s already added to the **Gitea** repo access list.  
- Erika will start next week; a welcome lunch is planned for the Leipzig office.  
- Lara’s departure was smooth; her handover notes are in the **Handbook** under *People & Office*.

---

## 7. Kudos  
- **Jonas** for quickly setting up the time-tracking guide.  
- **Miriam** for handling the support surge with calm and clarity.  
- **Sofia** for keeping the interview pipeline full despite the holiday season.  

---

## Q&A  

| Question | Asked by | Answer |
|----------|----------|--------|
| *When will we see the new support request template in the mailbox auto-reply?* | **Anna Müller** (Customer Success) | Jonas will have it live by 12 May 2023; the template links to the “Complete Report” guide in the Handbook. |
| *Will the Deutschlandticket subsidy be taxable?* | **Markus Weber** (Finance) | Finance confirms the €25 is a non-taxable benefit under current German tax law; it will appear as a separate line item in payslips. |
| *Do we have a plan to reduce the manual triage time for support emails?* | **Lea Schneider** (Product) | Yes – the template rollout is the first step; we will evaluate a possible integration with Dealbook CRM in Q3. |
| *Is there a timeline for the Front-end Engineer hire?* | **Thomas Kraus** (Engineering) | If the current candidates proceed, we aim to extend an offer by the end of May and have the new hire start in early July. |

---

## Action Items  

| Owner | Item | Due |
|-------|------|-----|
| **Jonas Albrecht** | Publish “How to submit a complete support request” in the Handbook and add template to auto-reply. | 12 May 2023 |
| **HR (Sofia Klein)** | Audit time-tracking compliance and report gaps. | 31 May 2023 |
| **Finance** | Process first Deutschlandticket reimbursements. | 15 May 2023 |
| **Support Lead (Miriam Schulz)** | Track reduction in manual triage time after template rollout. | 31 May 2023 |
| **Recruiter (Sofia Klein)** | Share interview feedback for Front-end & Sales Ops positions. | 09 May 2023 |
| **Jonas Albrecht** | Send reminder email with HR time-tracking quick-start guide. | 08 May 2023 |

*Next All-Hands:* **Thursday, 01 June 2023** – agenda to include Q2 product roadmap and updated support metrics.
