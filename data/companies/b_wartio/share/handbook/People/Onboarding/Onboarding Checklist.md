# Onboarding Checklist  
**Last updated:** 2025-02-03 by Mireia Somoza – People & Office Manager  

---

## 1. Overview  

Welcome to Wartio! This checklist guides you (and your manager/buddy) through the first 90 days. It aligns with German labour law (ArbZG, BUrlG, EntgFG), the GDPR/DSGVO, BDSG, and our ISO 27001 controls. All activities must be documented in **Peoplebase** (our HR tool) and any personal data handled in compliance with the **Data Protection Impact Assessment (DPIA)** for onboarding.

---

## 2. Timeline & Responsibilities  

| Phase | Owner(s) | Main Tasks | Documentation |
|-------|----------|------------|----------------|
| **Before Day 1** | HR, IT, Hiring Manager | Contract signing, laptop & device shipment, account provisioning | Peoplebase – “Onboarding Prep” record; DeviceHub – asset tag |
| **Day 1** | People Ops, Buddy | Welcome meeting, handbook tour, security basics | Peoplebase – “First-Day Log” |
| **Week 1** | Manager, Buddy, Product Team | Product training, shadow support (1 day), founders meet-and-greet | Peoplebase – “Training Plan” |
| **Month 1-3** | Manager, HR | Goal setting, probation-period check-in, feedback loop | Peoplebase – “Probation Review” |

> **Note:** All steps are mandatory unless a legal exemption applies (e.g., remote-work equipment restrictions).  

---

## 3. Detailed Checklist  

### 3.1 Before Day 1 – “Pre-Boarding”

| # | Action | Who | Deadline | GDPR/ISO 27001 Note |
|---|--------|-----|----------|----------------------|
| 1 | Send signed employment contract (electronic signature) | HR | ≥ 5 business days before start | Personal data stored in Peoplebase, encrypted at rest |
| 2 | Verify work-permit / residence permit (if non-EU) | HR | ≥ 5 business days | Record in Peoplebase, limited-access |
| 3 | Order laptop (standard - MacBook Pro / Windows Surface) and accessories (monitor, mouse, headset) | IT | ≥ 4 business days | Asset tag logged in DeviceHub |
| 4 | Ship laptop to home address (trackable carrier) | IT | ≥ 3 business days | Shipping data processed per BDSG § 9 |
| 5 | Create corporate email address & basic AD account | IT (Directory Services) | ≥ 2 business days | Password set via Vaultkey, MFA enforced |
| 6 | Provision access to core tools (Parley, Handbook wiki, Peoplebase) | IT | ≥ 2 business days | Access rights follow least-privilege principle |
| 7 | Send welcome packet (digital) – handbook link, onboarding schedule, buddy introduction | People Ops | ≥ 1 business day | No personal data transmitted outside secure channel |
| 8 | Collect emergency contact & tax info (Lohnsteuer) | HR | ≥ 1 business day | Stored in Peoplebase, consent documented |

### 3.2 Day 1 – “First Footsteps”

| Time | Activity | Owner | Remarks |
|------|----------|-------|---------|
| 09:00 – 09:30 | **Welcome & Administration** – sign-in at reception, receive badge, collect laptop | People Ops | Badge linked to employee ID in DeviceHub |
| 09:30 – 10:00 | **Buddy Introduction** – informal coffee (virtual or on-site) | Buddy | Buddy records first-day notes in Peoplebase |
| 10:00 – 11:00 | **Company Handbook Tour** – navigate the wiki, locate policies (e.g., Remote-Work, Data-Protection) | People Ops | Highlight ISO 27001 Annex A controls |
| 11:00 – 12:00 | **Security Basics** – Vaultkey password manager, MFA setup, phishing awareness | IT Security Lead | Completion logged in DeviceHub |
| 12:00 – 13:00 | Lunch (team) | Team | Optional – fosters integration |
| 13:00 – 14:30 | **IT & Tool Setup** – install Parley, configure email signatures, connect to VPN | IT | Verify device compliance (BitLocker/FileVault, OS patches) |
| 14:30 – 15:30 | **HR Basics** – review BUrlG vacation entitlement, EntgFG salary breakdown, work-time model | HR | Sign acknowledgement in Peoplebase |
| 15:30 – 16:30 | **Q&A / Open Forum** – address any immediate questions | People Ops | Record open items for follow-up |
| 16:30 – 17:00 | **Wrap-up & Next-Day Preview** | Buddy | Add “Day 1 Feedback” in Peoplebase |

### 3.3 Week 1 – “Getting Into the Flow”

| Day | Focus | Owner | Deliverable |
|-----|-------|-------|-------------|
| Mon | **Product Overview** – core features, roadmap, demo environment | Product Manager | Completed “Product Basics” quiz in Handbook |
| Tue | **Shadow Support (1 day)** – sit with Customer Success (CS) on live tickets | Buddy (CS) | Log of observed tickets in Support Tracker |
| Wed | **Team-Specific Tools** – see Section 4 | Respective Team Lead | Access confirmed |
| Thu | **Founders Meet-and-Greet** – company vision, culture, Q&A | Founders | Meeting minutes uploaded to Handbook wiki |
| Fri | **First-Week Review** – check-in on equipment, access, wellbeing | Manager | “Week 1 Check-in” note in Peoplebase |

### 3.4 Month 1-3 – “Embedding & Evaluation”

| Milestone | Owner | Action |
|-----------|-------|--------|
| **30 days** | Manager | Set SMART goals in Peoplebase; align with OKR cycle |
| **60 days** | HR & Manager | Conduct informal feedback session (focus on integration, workload) |
| **90 days** | Manager & HR | **Probation Review** – evaluate performance, discuss contract continuation, confirm salary & benefits. Document outcome in Peoplebase (signed by employee). |
| **Ongoing** | Employee | Submit vacation requests via Parley (integrated with calendar) – must respect BUrlG minimum 24 days/year. |

---

## 4. Team-Specific Onboarding Blocks  

### 4.1 Engineering  

| Item | Description | Owner |
|------|-------------|-------|
| **Gitea Access** | Repository read/write rights according to project; SSH keys stored in Vaultkey. | Lead Engineer |
| **Code-Review Training** | Intro to PR workflow, branch strategy, CI/CD pipeline. | Senior Engineer |
| **On-Call Rotation** | Overview of on-call schedule (starts after 3 months, unless otherwise agreed). Sign-up in DeviceHub “On-Call” calendar. | Ops Lead |
| **Security Scanning** | Run SAST/DAST tools on local machine; results stored in compliance repository. | Security Engineer |

### 4.2 Customer Success (CS)  

| Item | Description | Owner |
|------|-------------|-------|
| **Support Tracker** (internal ticket system) | Access rights (view & comment); ticket lifecycle training. | CS Manager |
| **Triage Rules** | Prioritisation matrix, SLA definitions (per BUrlG). | Senior CS Rep |
| **Product Knowledge** | Deep-dive into use-cases, demo environment, FAQ library. | Product Trainer |
| **Customer Data Handling** | GDPR-compliant data export/import; BDSG guidelines. | Data-Protection Officer |

### 4.3 Sales  

| Item | Description | Owner |
|------|-------------|-------|
| **Dealbook CRM** | Account creation, pipeline stages, opportunity tagging. | Sales Ops |
| **Contract Templates** | Access to standard SaaS agreements (incl. data-processing addendum). | Legal |
| **Quota & Compensation** | Explanation of EntgFG-aligned commission structure; entered into Peoplebase salary module. | Finance |
| **Lead-Generation Tools** | Intro to prospecting platforms (e.g., Karrierenetzwerk Sales Navigator) – ensure GDPR-compliant contact handling. | Sales Manager |

---

## 5. Compliance Checks  

1. **Data-Protection** – Every step that involves personal data (contract, emergency contacts, performance notes) must be logged with explicit consent in Peoplebase.  
2. **Work-Time Recording** – Employees must log working hours in Parley (integrated with time-tracking) to satisfy ArbZG.  
3. **Device Security** – All shipped devices must be encrypted, have BitLocker/FileVault enabled, and be enrolled in DeviceHub for remote wipe capability.  
4. **Access Review** – After 30 days, IT conducts a rights audit to ensure the principle of least privilege is maintained.  

---

## 6. Frequently Asked Questions (FAQ)

| Question | Short Answer |
|----------|--------------|
| *When will I receive my laptop?* | Usually 2-3 business days before start; tracking link is sent via Parley. |
| *Can I work from a coworking space?* | Yes, provided you have VPN access and the space complies with our security standards (ISO 27001 Annex A.6.2). |
| *How are holidays requested?* | Via the “Leave” module in Parley; approved by your manager and automatically logged for payroll. |
| *What if I need additional software?* | Submit a request in DeviceHub; IT will evaluate licensing and security impact. |
| *When does the probation period end?* | Standard probation is 3 months, extendable by mutual agreement up to 6 months. |

---

## 7. Contacts  

| Role | Name | Email | Chat/Parley |
|------|------|-------|--------------|
| People Operations Lead | Mireia Somoza | mireia.somoza@wartio.example | @mireia |
| IT Service Desk | Jonas Klein | it-support@wartio.example | @it-support |
| Data-Protection Officer | Dr. Laura Meyer | dpo@wartio.example | @dpo |
| Buddy (assigned per hire) | – | – | – |

---

*Prepared by the People & Office team, adhering to German labour and data-protection legislation, and aligned with Wartio’s ISO 27001 ISMS.*
