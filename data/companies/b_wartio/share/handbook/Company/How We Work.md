# How We Work  
**Last updated:** 2024-01-22 by **Jonas Albrecht**  

---  

## 1. Our Core Values  

At Wartio we succeed because we share a common set of values. They are the compass for every decision, interaction, and piece of work we produce.  

| Value | What it means for you | Why it matters |
|-------|----------------------|----------------|
| **Customer Obsession for Maintenance Teams** | Put the needs of the maintenance professionals who use our platform at the centre of every feature, bug-fix, and support interaction. Ask yourself: *“Will this help a mechanic solve a problem faster or safer?”* | Our product exists to make field service teams more efficient. When we live this value, our customers stay loyal and our growth accelerates. |
| **Ship Small** | Release early, iterate fast. Break large initiatives into bite-sized, shippable pieces that can be delivered to a customer within weeks, not months. | Small releases reduce risk, give us real-world feedback quickly, and keep the momentum alive across the whole organisation. |
| **Write Things Down** | Capture decisions, processes, and learnings in a permanent location (see *Documentation* below). Avoid “tribal knowledge”. | Written knowledge is searchable, auditable, and survives turnover – essential for a remote-first, ISO-27001-certified environment. |
| **Own Your Outcomes** | Take responsibility for the results of your work, not just the tasks you complete. If something goes wrong, own the fix; if it succeeds, own the celebration. | Ownership drives accountability, continuous improvement, and a sense of pride in what we build. |

All team members are expected to embody these values daily. During performance discussions we will assess how well you live them, and we celebrate exemplary behaviour in our *Friday Update* and *All-Hands* sessions.

---

## 2. Rituals & Cadences  

Rituals give us rhythm, alignment, and a shared sense of purpose. Attendance is mandatory unless a legitimate conflict (e.g., illness, approved leave) is communicated in advance via **Parley**.

| Ritual | Frequency | Audience | Goal | Typical Length |
|--------|-----------|----------|------|----------------|
| **Friday Update** | Weekly (Friday, 09:00 CET) | All staff (English) | Share progress, blockers, and celebrate wins from the week. | 30 min (live) + written summary in **Handbook wiki** |
| **All-Hands** | Monthly (first Tuesday, 10:00 CET) | Entire company | Company-wide update from leadership, Q&A, product roadmap, OKR review. | 60 min |
| **Leadership Sync** | Bi-weekly (Wednesday, 15:00 CET) | Leadership team (CEO, CTO, CPO, CFO, People Lead) | Align on strategic priorities, cross-functional dependencies, and resource allocation. | 45 min |
| **Quarterly Planning** | Quarterly (first week of Q2, Q3, Q4, Q1) | All product & engineering squads + leadership | Set quarterly objectives, key results, and allocate capacity. | 2-day workshop (remote & in-office) |
| **Team Retro** | End of each sprint (2-week cadence) | Squad members | Reflect on what worked, what didn’t, and agree on improvement actions. | 60 min (squad) |
| **One-to-One** | Monthly (or as needed) | Manager ↔ Direct report | Personal development, feedback, workload balance, career goals. | 45 min |

All meeting notes are stored in the **Handbook wiki** under the appropriate section (e.g., `Rituals/All-Hands`). Summaries are also posted in the **Friday Update** channel on **Parley**.

---

## 3. Language Policy  

- **Company Language:** English is the official language for all internal communication, documentation, and tooling (e.g., commit messages in **Gitea**, tickets in **Dealbook CRM**, entries in **Peoplebase**).  
- **Customer Communication:** German is used when speaking with German-speaking customers, especially in support tickets and sales calls. All customer-facing written material (emails, knowledge-base articles) must be available in both English and German.  
- **Code & Technical Artifacts:** English for all identifiers, comments, and commit messages.  
- **Exceptions:** If a team member is not comfortable writing in English, they may draft a document in German and request a peer review for translation. The final version must be stored in English for consistency.

---

## 4. Decision-Making Framework  

Wartio follows a **“light-touch, accountable”** decision model that balances speed with responsibility.

| Decision Type | Who decides | Process |
|---------------|-------------|---------|
| **Strategic (Company-wide)** | Leadership team (CEO, CTO, CPO, CFO, People Lead) | Proposals are drafted in the **Handbook wiki**, discussed in the **Leadership Sync**, and ratified in the **Quarterly Planning** session. |
| **Product / Feature Prioritisation** | Product Owner + Engineering Lead (with input from Design) | Uses the **RICE** scoring model, documented in **Dealbook CRM**, and reviewed in the squad’s sprint planning. |
| **Technical Architecture** | Architecture Review Board (senior engineers & CTO) | Decision recorded in an ADR (Architecture Decision Record) stored in **Gitea** under `docs/adr/`. |
| **Operational / Process** | Squad Lead or People Lead (depending on scope) | Drafted in **Peoplebase**, discussed in the next **Friday Update**, and finalised within 5 working days. |
| **Hiring** | Hiring Manager + People Lead | Interview panel evaluates using the **Wartio Hiring Scorecard**, final sign-off by People Lead. |
| **Budget / Expenditure > €5,000** | CFO + CEO | Business case submitted in **Peoplebase**, approved in the next **All-Hands** (or emergency meeting). |

**Escalation:** If a decision cannot be reached within the defined timeframe, the issue is escalated to the next level of authority (e.g., from Squad Lead to Leadership Sync). All escalations must be logged in **Parley** for transparency.

---

## 5. Where Documentation Lives  

A single source of truth is essential for compliance (ISO 27001, GDPR) and for scaling our remote, international team.

| Artifact | Primary Repository | Access |
|----------|-------------------|--------|
| **Product Requirements & Roadmaps** | **Dealbook CRM** (Project objects) | All product & engineering staff |
| **Code & Technical Docs** | **Gitea** (repositories) + `docs/` folder | Engineers, reviewers, auditors |
| **Company Policies & Handbooks** | **Handbook wiki** (Handbook-style) | Everyone (read-only by default) |
| **HR & Personnel Records** | **Peoplebase** (secured, GDPR-compliant) | HR, managers, employee (own record) |
| **Passwords & Secrets** | **Vaultkey** (encrypted vault) | Authorized users only (role-based) |
| **Device Inventory & MDM** | **DeviceHub** | IT, security team |
| **Meeting Notes & ADRs** | **Handbook wiki** (sub-pages) | All staff (read) |
| **Chat History** | **Parley** (archived per channel) | All staff (searchable) |

### Naming & Tagging Conventions  

- **Files:** `YYYYMMDD-<project-code>-<short-description>.md` (e.g., `20240122-ENG-ship-small.md`).  
- **Tags in Wiki:** `#policy`, `#process`, `#adr`, `#meeting`.  
- **Gitea Issues:** Prefix with squad code (e.g., `ENG-123`) and include the relevant **RICE** score in the description.  

All new documents must be linked from the **Handbook wiki index** so they appear in the global search. When a document is retired, move it to the `archive/` folder and keep a one-sentence rationale in the index.

---

## 6. Compliance & Security Touchpoints  

Because we are ISO 27001 certified and operate under German law, several rituals intersect with our everyday work:

1. **Data-Protection Impact Assessments (DPIA)** – Required for any new feature that processes personal data. The assessment lives in **Peoplebase** under the “Compliance” folder and must be signed off by the Data-Protection Officer before development starts.  
2. **Change Management** – All production-affecting changes go through a **Change Request** in **Dealbook CRM**, reviewed in the **Leadership Sync**, and documented in an ADR.  
3. **Access Reviews** – Quarterly review of permissions in **Vaultkey**, **DeviceHub**, and **Gitea**. Results are recorded in **Peoplebase** and shared in the **All-Hands**.  
4. **Incident Reporting** – Any security or privacy incident must be reported within 24 h via the “Incident” channel in **Parley** and logged in **DeviceHub**. Follow the ISO 27001 incident-response playbook (stored in the wiki).  

---

## 7. Getting Started Checklist (New Joiners)  

| Step | Tool | Owner | Deadline |
|------|------|-------|----------|
| Create corporate email & add to **Parley** | Email system | IT | Day 1 |
| Accept invitation to **Vaultkey** & generate master password | Vaultkey | IT | Day 1 |
| Enrol device in **DeviceHub** (MDM) | DeviceHub | IT | Day 1 |
| Join squad’s **Parley** channel & read the latest **Friday Update** | Parley | Squad Lead | Day 1 |
| Complete **Peoplebase** onboarding profile (including GDPR consent) | Peoplebase | HR | Day 2 |
| Review the **Handbook wiki** sections: Values, Rituals, Decision-Making | Handbook wiki | Mentor | Day 3 |
| Pair-program on a “Ship Small” ticket in **Gitea** | Gitea | Squad buddy | Week 1 |
| Attend first **All-Hands** and introduce yourself | Parley (video) | All | Week 1 |

---

## 8. Continuous Improvement  

We treat our way of working as a living system. Every quarter we run a **Process Health Survey** (anonymous in **Peoplebase**) and use the results to:

- Refine rituals (e.g., adjust All-Hands length).  
- Update the **Decision-Making Framework** if bottlenecks appear.  
- Add new documentation templates to the **Handbook wiki**.  

Your feedback is crucial—share it in the **Process-Improvement** channel on **Parley** or directly with your manager.

---  

*By aligning daily actions with these principles, we create a transparent, high-performing environment that delivers real value to our customers while respecting legal and security obligations.*
