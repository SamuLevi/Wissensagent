# Wartio All-Hands – 06 April 2023  

**Date:** Thursday, 06 April 2023  
**Host:** Jonas Albrecht  
**Notes:** Hannah Brückner  

**Participants:** 34 of 35 (office & remote) – see attendance sheet  
**Absent:** Loretta Ficino  

---

## Agenda  

1. Product updates – Release 3.2 (Wartio Connect GA)  
2. Upcoming HR initiatives  
   - Time-tracking rollout (02 May)  
   - Deutschlandticket subsidy (01 May)  
3. Support & operations – current load & triage  
4. People & culture – hiring, onboarding, recent changes  
5. Kudos & open Q&A  

---

### 1. Product Update – Release 3.2 (already live)  

* **Wartio Connect** reached General Availability on 03 April 2023, bundled with the launch of **Voßkamp VOSS-Control 3** series.  
* Early feedback from the pilot customers is positive – integration with their existing VOSS-Control hardware is smooth, and the new API endpoints are being used in several proof-of-concepts.  
* The engineering team (including our newest Backend Engineer, **Ralf-Peter Krause**, who started on 23 April) will monitor usage metrics in Grafana and collect any post-launch tickets in the tracker.  

---

### 2. Upcoming HR Initiatives  

#### a. Time-tracking for all employees (02 May)  
* Required by German law.  
* Implementation will be a simple weekly entry in the HR tool – no need for daily logs.  
* Jonas will present a short demo in the next sprint demo session.  

#### b. Deutschlandticket subsidy (01 May)  
* Wartio will contribute **€25 per month** to each employee’s Deutschlandticket.  
* Payroll will handle the monthly credit; HR will distribute a short FAQ by end of April.  

---

### 3. Support & Operations – Ongoing Situation  

* The volume of incoming **support@wartio.example** mails remains high.  
* Many tickets arrive with incomplete information, forcing manual triage before they can be entered into the tracker (Dealbook CRM).  
* Action: The Support Lead will introduce a short template for customers to fill in when opening tickets – to be shared in the next client newsletter.  

---

### 4. People & Culture  

* **Hiring & onboarding** continues for several positions (Frontend, Sales, Customer Success).  
* **Ralf-Peter Krause** joined as Backend Engineer (remote) on 23 April – onboarding is in progress; he will be paired with a mentor from the backend squad.  
* **Lara Costa** (People & Office Manager) will leave Wartio; her last day is **12 April**.  
  * Lara will hand over office logistics, vendor contracts, and the employee handbook wiki to **Mina Schulz** (Operations).  
  * A farewell coffee will be scheduled for 11 April (virtual link for remote staff).  

---

### 5. Kudos  

* **Jonas Albrecht** – thanks for steering the successful GA release on short notice.  
* **Mina Schulz** – great work coordinating the remote onboarding checklist for new hires.  

---

## Q&A  

| Questioner | Question | Answer |
|------------|----------|--------|
| **Tom Becker** (Sales) | Will the Deutschlandticket subsidy be reflected in our monthly payslips automatically? | Yes. HR will add a line item “Deutschlandticket subsidy” to each payslip starting May 1. |
| **Sofia Müller** (Support) | Can we automate the extraction of key fields from support emails to reduce manual work? | We are evaluating a simple rule-based parser in Gitea; a prototype should be ready for testing in the next sprint. |
| **Lars Neumann** (Engineering) | How will we track the adoption rate of Wartio Connect among the VOSS-Control customers? | Adoption metrics will be visualised in Grafana dashboards; Ralf-Peter will set up a daily job to pull usage stats. |
| **Anna Weber** (Customer Success) | Is there a plan to provide a quick-start guide for the new time-tracking feature? | Yes – the HR team will publish a one-page guide in the Handbook wiki a week before the rollout. |

---

## Action Items  

| Owner | Action | Due |
|-------|--------|-----|
| **Jonas Albrecht** | Share a brief demo of the weekly time-tracking entry in the HR tool. | 28 April |
| **HR Team (Mina Schulz)** | Publish Deutschlandticket FAQ and update payroll settings. | 30 April |
| **Support Lead** | Draft and circulate the ticket-submission template to customers. | 05 May |
| **Ralf-Peter Krause** | Set up Grafana dashboard for Wartio Connect usage metrics. | 15 May |
| **Operations (Mina Schulz)** | Complete handover of office logistics from Lara Costa. | 12 April |
| **All Employees** | Add your weekly time-tracking entries starting 02 May. | Ongoing |

---  

*Company numbers (ARR ≈ €1.97 M, 102 customers) remain unchanged and will be reiterated in the next financial update.*
