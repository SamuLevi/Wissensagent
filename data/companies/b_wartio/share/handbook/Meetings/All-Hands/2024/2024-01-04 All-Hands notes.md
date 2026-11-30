# All-Hands Meeting – 04 January 2024  

**Host:** Mira Okafor  
**Notes:** William Macedo  

**Participants (32/38):**  
Mira Okafor, Lukas Pohl, Petra Monteiro, Jonas Albrecht (absent), Katrin Seidel (absent), Hannah Brückner (absent), Loretta Ficino (absent), Selmin Akdeniz (absent), Chelo Puig (absent) and the remaining team members (see attendance sheet).  

---

## Agenda  

1. Company numbers – ARR & customer base  
2. Incident recap – INC-2023-12  
3. Upcoming Release 4.0 – permission model & SSO  
4. Customer spotlight – Voßkamp roadmap  
5. Support workload & triage process  
6. People updates – joiners & leaver  
7. Kudos & open Q&A  

---

### 1. Company numbers  
- **ARR:** ~ €2.31 M (current month)  
- **Customers:** 118 active contracts  

The figures remain stable; we will keep tracking churn and expansion in the next quarterly review.

### 2. Incident recap – INC-2023-12  
- Date: 12 December 2023  
- Impact: Login failures for ~40 minutes, severity 2.  
- Resolution: Restored via Gitea authentication patch; post-mortem posted to the Handbook wiki.  
- Take-away: Monitoring thresholds for login endpoints have been tightened; Grafana dashboards now include a “login-latency” alert.

### 3. Upcoming Release 4.0 (13 February 2024)  
- **New permission model:** Roles are now scoped per site rather than globally.  
- **SSO:** OpenID Connect (OIDC) integration will be available out-of-the-box.  
- Development is on track in Dealbook CRM’s release pipeline; QA is scheduled for the week of 06 Feb.  
- Documentation will be added to the Handbook wiki before the rollout.

### 4. Customer spotlight – Voßkamp  
- Our largest reference customer continues to co-design **VOSS-Control 3** and **Connect**.  
- Joint roadmap items: real-time asset health dashboards and API-first integration for their field teams.  
- Next sync call: 20 January 2024 (internal prep on 18 Jan).

### 5. Support workload  
- Volume of incoming mails to **support@wartio.example** remains high.  
- Many tickets arrive as incomplete reports, requiring manual triage into the internal tracker.  
- Action: Draft a short “how to submit a support request” guide in the Handbook and circulate it next week.  
- Consideration: Evaluate a lightweight form in Dealbook CRM to capture required fields up front.

### 6. People updates  
| Name | Role | Start / End | Notes |
|------|------|------------|-------|
| **Lukas Pohl** | Sales Development Representative (GTM, Leipzig) | 01 Feb 2024 | Joined the sales team; will focus on inbound lead qualification. |
| **Petra Monteiro** | Finance Manager (OPS, Leipzig) | 11 Dec 2023 | Already onboard; handling month-end close and ARR reporting. |
| **Hernando Figuerola** | (Mitarbeiter) | Left 11 Dec 2023 | Thank you for your contributions; farewell lunch on 13 Dec. |
| **Christmas Party 2023** | – | 08 Dec 2023 | Held at the local venue; great turnout and team spirit. |

### 7. Kudos  
- **Mira Okafor** – excellent facilitation of the Q3 sprint demo.  
- **Petra Monteiro** – fast turnaround on the new ARR dashboard.  
- **Lukas Pohl** – already secured two qualified leads in his first week of onboarding.

---

## Q&A  

| Question (by) | Question | Answer |
|----------------|----------|--------|
| **Katrin Seidel** (absent, but answer shared) | Will the new permission model affect existing API keys? | Existing keys continue to work; they inherit the site-level permissions of the user who created them. We will add a migration note in the release notes. |
| **Hannah Brückner** (absent) | Can we get a template for a complete support report? | Yes – the support team will publish a one-page template in the Handbook by next Monday. |
| **Selmin Akdeniz** | How does the OIDC SSO integrate with existing LDAP directories? | The OIDC provider can be configured to proxy LDAP authentication; our docs include a step-by-step example for Azure AD and OpenLDAP. |
| **Chelo Puig** | Will the ARR figure include the new contracts signed in December? | The €2.31 M figure already reflects all signed contracts up to the end of this month, including the two new enterprise deals. |

---

## Action Items  

| Owner | Action | Due |
|-------|--------|-----|
| **Mira Okafor** | Publish post-mortem of INC-2023-12 on the Handbook wiki | 08 Jan |
| **Product Lead** | Finalise permission-model docs and OIDC configuration guide | 10 Jan |
| **Support Lead** | Create and circulate the “complete support report” template | 09 Jan |
| **Finance (Petra Monteiro)** | Update ARR dashboard with February forecast | 12 Jan |
| **Team** | Add “How to submit a support request” page to the Handbook | 15 Jan |
| **All** | Review the upcoming roadmap items for Voßkamp and provide feedback | 18 Jan |

*Next All-Hands:* Thursday, 15 February 2024 – agenda will include Release 4.0 rollout status and Q2 OKR check-in.
