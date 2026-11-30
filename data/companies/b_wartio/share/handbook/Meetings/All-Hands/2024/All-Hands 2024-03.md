**Wartio GmbH – All-Hands Meeting Notes**  
**Date:** Thursday, 07 March 2024  
**Host:** Jonas Albrecht  
**Notes:** Hannah Brückner (Support Lead)  

---

### Participants
32 of 39 team members attended (both on-site and remote).  

**Absent:** Tobias Lang, Phillip Newman, Henni Gumprich, Bianka Bracha, Anastazja Humeniuk, William Macedo, Débora Soares  

---

## Agenda & Highlights  

| Item | Discussion |
|------|------------|
| **Company numbers** | ARR is currently about **EUR 2.43 M** and we serve **123 customers** (as of this month). These figures were reiterated as a baseline for our growth targets. |
| **Product & releases** | - **Release 4.0** (deployed 13 Feb 2024) introduced the new permission model (roles per site) and SSO via OIDC.<br>- **Incident INC-2024-02** (15 Feb 2024) – a Sev-2 permission error surfaced after the 4.0 upgrade. The issue was resolved within a few hours; the root cause was a mis-aligned role-mapping table. |
| **Support updates** | - On 1 Mar 2024 we launched a **new issue template** in the public tracker (fields: tenant, version, device, steps). The template is now mandatory for all new tickets.<br>- Ongoing pain points: many incoming support@ emails lack the required details, leading to manual triage and incomplete reports in the tracker. |
| **Hiring plan (post-Series A)** | We aim to add **≈10 new roles** across Engineering, Customer Success, and Sales within the next 12 months. The focus will be on scaling the backend team and expanding the CS front-line. |
| **People** | No new joiners or leavers were announced this week. |
| **Kudos** | – The Ops team received thanks for keeping Grafana dashboards up-to-date during the 4.0 rollout.<br>– The Development squad was praised for the swift hot-fix on the permission incident. |
| **Q&A** | See section below. |

---

## Q&A  

| Questioner | Question | Answer (by Jonas) |
|------------|----------|--------------------|
| **Marta Köhler** (Engineering) | “Will the new permission model affect any existing API integrations?” | “Existing integrations continue to work. The API now returns role information per site; if a client relies on a global role, they should adapt to the per-site scope. We’ll add a note to the developer docs.” |
| **Lars Schmidt** (Customer Success) | “Can we automate the extraction of required fields from support@ mails to reduce manual triage?” | “We’re evaluating a small script in Gitea that parses incoming mail subjects for the template fields. It should reduce the manual step but will need a brief rollout period.” |
| **Nina Patel** (Sales) | “Do we have a timeline for the next hiring wave, especially for sales reps?” | “The first batch of engineering hires is slated for Q2. Sales recruitment will follow in Q3, after the engineering capacity is stable.” |
| **Stefan Braun** (Product) | “Is there any plan to extend SSO beyond OIDC (e.g., SAML) for larger enterprises?” | “Yes, SAML support is on the roadmap for the next major release (v5.0). It’s a lower priority than stabilising the current OIDC flow, but it’s in the backlog.” |

---

## Action Items  

| Owner | Action | Due |
|-------|--------|-----|
| **Jonas Albrecht** | Publish a short FAQ on the new permission model and its API impact in the Handbook wiki. | 15 Mar 2024 |
| **Hannah Brückner** | Draft a guide for customers on filling the new issue template; circulate to CS team. | 12 Mar 2024 |
| **Lena Vogel (Engineering)** | Prototype the Gitea script that auto-extracts template fields from support@ emails. | 22 Mar 2024 |
| **Markus Weber (HR)** | Finalise the job descriptions for the 10 planned hires and open the listings on the company careers page. | 31 Mar 2024 |
| **Stefan Braun** | Add a placeholder for SAML SSO in the product roadmap (v5.0) and share it with the team. | 20 Mar 2024 |
| **All participants** | Review the meeting notes in the Handbook wiki and add any missing comments by end of week. | 10 Mar 2024 |

---

*Next All-Hands:* **Thursday, 04 April 2024** – agenda to include Q2 OKR check-in and a deep-dive on the upcoming hiring wave.
