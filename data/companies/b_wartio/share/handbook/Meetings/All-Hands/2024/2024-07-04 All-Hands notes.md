## All-Hands Meeting – 04 July 2024  

**Host:** Mira Okafor  
**Participants (26/38):**  
Mira Okafor, Nigel Davies, Lena Schmidt, Tomasz Nowak, Ana Rossi, Ben Klein, Carla Mendoza, Daniel Fischer, Eva Liu, Florian Berg, Greta Hansen, Hugo Müller, Isabelle Dubois, Jan Petrov, Katrin Weber, Luis Gomez, Marta Sanchez, Nils Jensen, Olivia Brown, Pavel Kozlov, Quentin Leclerc, Rosa Silva, Sven Krause, Timo Kraus, Ulrike Neumann, Victor Chen, Yara Ali  

**Absent:** Jonas Albrecht, Kevin Lorenz, Sofia Marquardt, Соломія Луценко, Mariusz Möchlichen, Loretta Ficino, Demiriz Akar, Phillip Newman  

**Company numbers (as of this month):**  
- ARR: **≈ €2.66 M**  
- Customers: **132**  

---

### Agenda
1. Review of recent incident (INC-2024-06)  
2. Upcoming Summer Party (05 July)  
3. Voßkamp reference account – roadmap update  
4. Support load & process improvements  
5. Recurring items (numbers, product releases, joiners/leavers, kudos)  
6. Q&A  

---

### 1. Incident INC-2024-06 – Duplicate Work Orders (Sev 3)  
*What happened:* On 20 June the alarm-rule engine generated duplicate work orders for a subset of sensors. The issue was classified as severity 3.  
*Resolution:* The rule-engine team rolled back the recent rule change, cleared the duplicates in the tracker, and added a safeguard in Gitea to prevent the same configuration from being applied twice.  
*Impact:* No customer-facing outage; only internal ticket noise.  

**Take-away:** We will add a post-deployment checklist for alarm-rule changes to the Handbook wiki.

---

### 2. Summer Party – 05 July 2024  
The summer party will be held on Tuesday, 5 July, starting at 16:00 in the courtyard of our Leipzig office. Food trucks, a DJ, and a short “Wartio-Year-in-Review” video will be provided. Remote staff will join via a dedicated Videocall room; a small snack box will be shipped to each remote participant.  

**Logistics lead:** Lena Schmidt (will share the final agenda by Friday).  

---

### 3. Voßkamp – Largest Reference Customer  
Voßkamp continues to be our flagship reference account. The joint roadmap currently includes:  

| Item | Status | Owner |
|------|--------|-------|
| **VOSS-Control 3** (new UI & predictive maintenance module) | Prototype demo scheduled for 19 July | Tomasz Nowak |
| **Connect** (API gateway for third-party integration) | API spec draft under review | Ana Rossi |

Both teams are using Dealbook CRM to track milestones and the Handbook wiki for documentation. The next joint steering meeting is set for 12 July.

---

### 4. Support Load – Manual Triage Issues  
Our support inbox (support@wartio.example) still receives a high volume of incomplete reports. The current workflow requires manual copying of email data into the internal tracker, which is time-consuming and error-prone.  

**Proposed actions:**  

- Introduce a simple intake form (hosted on Grafana) that forces reporters to fill key fields before submission.  
- Pilot an automated email-to-tracker parser for the “new ticket” tag, starting 15 July.  
- Assign Carla Mendoza as the point-person for the pilot; she will report back after two weeks.

---

### 5. Recurring Items  

- **Company numbers:** ARR ≈ €2.66 M; 132 customers – unchanged from last month.  
- **Product releases:** VOSS-Control 2.5 patch rolled out on 02 July; next major release (VOSS-Control 3) slated for early September.  
- **People:** Welcome our new Front-End Engineer, **Victor Chen** (started 01 July). No departures this month.  
- **Kudos:**  
  - **Ben Klein** for swiftly handling the duplicate-order incident.  
  - **Greta Hansen** for the excellent customer demo to Voßkamp last week.  

---

### 6. Q&A  

| Question | Asked by | Answer |
|----------|----------|--------|
| **When will the new intake form be live?** | **Lena Schmidt** | The form will be built in Grafana by 14 July; we aim for a soft launch on 15 July after the pilot parser is in place. |
| **Will the summer party have any activities for remote staff?** | **Luis Gomez** | Yes – we’ll stream the DJ set and the “Year-in-Review” video. A snack box with local treats will be delivered to each remote participant on the day. |
| **How are we tracking progress on VOSS-Control 3?** | **Tomasz Nowak** | All milestones are logged in Dealbook CRM; the latest prototype demo is scheduled for 19 July and will be recorded for internal review. |
| **Can we get a report on the volume of incomplete support tickets?** | **Olivia Brown** | Carla Mendoza will extract the numbers from the tracker and share a brief summary in the next all-hands (by 18 July). |

---

## Action Items  

| Owner | Action | Due |
|-------|--------|-----|
| **Lena Schmidt** | Finalise Summer Party agenda & share with all staff | 05 July |
| **Tomasz Nowak** | Prepare VOSS-Control 3 prototype demo & record | 19 July |
| **Ana Rossi** | Finalise Connect API spec and circulate for review | 12 July |
| **Carla Mendoza** | Set up intake form in Grafana; run email-to-tracker pilot | 15 July |
| **Victor Chen** | Pair with senior engineer to onboard on VOSS-Control codebase | 10 July |
| **Greta Hansen** | Draft a short case study on Voßkamp success for the Handbook wiki | 20 July |

*Prepared by Nigel Davies, Customer Success Manager – 04 July 2024*
