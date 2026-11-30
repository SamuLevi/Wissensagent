# All-Hands Meeting – 06 Nov 2025  

**Host:** Jonas Albrecht  
**Participants:** 37 of 40 (office & remote)  
**Absent:** Tobias Lang, Lilla Scotto, William Macedo  
**Notes taken by:** Dennis Wong  

---

## Agenda  
1. Company snapshot – ARR & customers  
2. Incident recap – INC-2025-11 (search slowdown)  
3. Ongoing projects – VOSS-Control 3 & Connect roadmap  
4. Support workload & triage process  
5. People updates – new joiner Jennifer Gonzalez  
6. Upcoming events – Hack Days (20 Nov) & Christmas party (5 Dec)  
7. Kudos & Q&A  

---

### 1. Company snapshot  
- **ARR:** ~ €3.51 M (current month)  
- **Customers:** 167 active accounts  

These figures were read out by Jonas and will be refreshed each All-Hands.

---

### 2. Incident recap – INC-2025-11  
- **What:** Search performance degraded after the 5.0 release (Severity 3).  
- **When:** Detected on 03 Nov, resolved within a few hours.  
- **Impact:** Minor latency for end-users; no SLA breach.  
- **Take-away:** The incident highlighted the need for better post-release monitoring of search indices.  

*No further action required beyond the post-mortem already circulated.*

---

### 3. Ongoing projects – VOSS-Control 3 & Connect  
- **Customer:** Voßkamp remains our largest reference account.  
- **Roadmap items:**  
  - **VOSS-Control 3** – final UI tweaks, scheduled for the next minor release (6.1).  
  - **Connect** – API extensions requested by Voßkamp; development sprint starts next week.  
- **Status:** Both items are on track; product team will share a detailed timeline in the next product sync.

---

### 4. Support load & triage  
- **Current situation:** A growing number of incomplete support reports.  
- **Process:** Support emails still land in the generic `support@wartio.example` inbox and are manually entered into the tracker (Gitea).  
- **Pain points:** Manual triage consumes ~ 15 % of the support team’s capacity.  
- **Next step:** Pilot a template-based submission form in Dealbook CRM for all new tickets (target rollout: early December).  

---

### 5. People update – Jennifer Gonzalez  
- **Role:** Product Manager (PROD), Leipzig office.  
- **Start date:** 23 Oct 2025.  
- **Focus:** Driving the VOSS-Control roadmap and coordinating cross-functional feature requests.  
- **Welcome:** The team gave a brief virtual shout-out; Jennifer will host a “getting-to-know-you” coffee chat next week.

---

### 6. Upcoming events  

| Date | Event | Details |
|------|-------|---------|
| 20 Nov 2025 | **Hack Days** (2-day) | Open-topic internal hackathon. Teams form spontaneously; ideas can be anything from internal tooling to product prototypes. |
| 05 Dec 2025 | **Christmas party** | In-office celebration (food, drinks, secret-Santa). RSVP by 20 Nov in the Handbook wiki. |

---

### 7. Kudos  
- **Maria Schreiber** (Engineering) – quick fix on the search index after the incident.  
- **Lars Becker** (Support) – handled a high-volume ticket surge on 01 Nov with exemplary composure.  

---

## Q&A  

| Question (by) | Question | Answer |
|----------------|----------|--------|
| **Anna Keller** | “Will the new ticket template capture the missing details we often need for reproducibility?” | Yes. The template includes fields for environment, steps to reproduce, and logs. We’ll iterate based on early feedback. |
| **Markus Weber** | “Is there any plan to automate the triage of incoming support emails?” | The pilot with Dealbook CRM will reduce manual entry. Automation of classification is on the roadmap for Q1 2026. |
| **Sofia Neumann** | “When can we expect the first UI mock-ups for VOSS-Control 3?” | Jennifer and the design team aim to have initial mock-ups ready for the product sync on 13 Nov. |
| **Felix Braun** | “Will the Hack Days be open to non-technical staff?” | Absolutely. The event is deliberately open-topic; ideas from any department are welcome. |

---

## Action Items  

| Owner | Action | Due |
|-------|--------|-----|
| Jonas Albrecht | Upload the post-mortem for INC-2025-11 to the Handbook wiki. | 08 Nov |
| Support Lead (Lena Müller) | Set up the Dealbook CRM ticket template and communicate the new process. | 30 Nov |
| Jennifer Gonzalez | Present VOSS-Control 3 UI mock-ups at the product sync. | 13 Nov |
| HR / Office Ops | Send Christmas party RSVP reminder. | 20 Nov |
| All employees | Register interest for Hack Days teams in the shared Chat channel. | 15 Nov |

---  

*Next All-Hands: 04 Dec 2025 – agenda will include year-end metrics and holiday schedule.*
