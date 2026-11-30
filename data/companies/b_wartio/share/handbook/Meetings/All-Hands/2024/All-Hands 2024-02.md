**All-Hands Meeting – 01 February 2024**  
**Host:** Jonas Albrecht  
**Notes:** Dennis Wong  

---

### Participants  
All 39 team members were present (both in-office and remote). No absences.

---

## 1. Release 4.0 (planned for 13 February 2024)

* **New permission model** – sites will now have role-based access control. Each user can be assigned one or more roles per site (e.g., “Technician”, “Site-Manager”, “Viewer”). This replaces the current global-role system.
* **SSO via OIDC** – we will support OpenID Connect for single-sign-on, making it easier for enterprise customers to integrate Wartio with their identity providers.
* **Impact on existing customers** – a migration script will be provided. Existing admins will receive a short guide in the next release notes.  
* **Read-only preview** – the feature branch is currently on the *release-4.0* branch in Gitea; QA is running smoke tests in Grafana dashboards.

---

## 2. Support Load – Ongoing

* **Incomplete reports** – many incoming tickets from `support@wartio.example` lack essential information (e.g., environment, steps to reproduce). This forces manual follow-up and slows resolution.
* **Current workflow** – support emails are manually copied into the internal tracker (Dealbook CRM). The team spends roughly 15 % of its time on triage.
* **Short-term improvement** – a template will be added to the auto-reply from the support address, prompting senders to include the missing fields. The template is already drafted in the Handbook wiki and will be activated next week.

---

## 3. Hiring & Onboarding

* **Headcount growth** – we are actively recruiting for two additional backend engineers and one product designer. Job postings are live on Karrierenetzwerk and our career page.
* **Onboarding checklist** – the HR team updated the onboarding guide in the Handbook wiki to include:
  * Gitea access (repo read/write)
  * Dealbook CRM sandbox account
  * Introductory Grafana dashboards
  * First-week buddy (currently assigned per department)
* **Feedback loop** – new hires are asked to fill a short survey after two weeks to spot any gaps in the process.

---

## 4. New Joiner – Lukas Pohl

* **Role:** Sales Development Representative (GTM, Leipzig)  
* **Start date:** 01 February 2024 (today)  
* **First week focus:**  
  * Learning the product through the Handbook wiki and demo environment.  
  * Shadowing senior SDRs on outbound calls.  
  * Setting up his Gitea account for internal documentation contributions.  
* **Buddy:** Anna Müller (Customer Success) will be his primary point of contact for the first month.

---

## Kudos

* **Mia Schmidt** (Engineering) – thanks for resolving the recent Grafana alert spike ahead of schedule.  
* **Tom Becker** (Customer Success) – great job on the onboarding webinar for the new “Site-Analytics” feature.  

---

## Q&A

| Question | Asked by | Answer |
|----------|----------|--------|
| When will the migration script for the new permission model be available for customers? | **Laura Köhler** (Product) | The script will be bundled with the 4.0 release on 13 Feb. We’ll also provide a manual migration guide for customers who prefer a step-by-step approach. |
| Can we automate the triage of support emails into Dealbook CRM? | **Markus Feldmann** (Engineering) | A small automation prototype is being built in Python; it will parse the email body and create a ticket with the required fields. Expected rollout is mid-March. |
| How many open SDR positions are we still looking to fill? | **Sofia Neumann** (HR) | Two SDR roles are open; one for the Berlin market and one for the DACH region. |
| Will the new SSO feature support Azure AD out of the box? | **Jonas Albrecht** (CEO) | Yes – Azure AD is on the list of pre-configured OIDC providers for the initial release. Additional providers can be added via configuration. |

---

## Action Items

| Owner | Item | Due |
|-------|------|-----|
| **Jonas Albrecht** | Approve final release notes for 4.0 and communicate the migration timeline to all customers. | 08 Feb 2024 |
| **Mia Schmidt** | Publish the support-email template in the Handbook wiki and enable it on the support inbox. | 05 Feb 2024 |
| **Markus Feldmann** | Deliver the prototype automation script for email triage to the support lead. | 20 Feb 2024 |
| **Anna Müller** | Conduct a 30-minute onboarding session with Lukas on the product demo environment. | 07 Feb 2024 |
| **HR Team** | Post the two remaining SDR openings on the career portal and schedule initial interviews. | Ongoing (target first interview by 12 Feb) |

---

*Company numbers (ARR ≈ €2.36 M, 120 customers) remain unchanged and will be reiterated in the next quarterly update.*
