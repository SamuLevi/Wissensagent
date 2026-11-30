# All-Hands Meeting – 02 January 2025  

**Host:** Katrin Seidel  
**Notes:** Nigel Davies (Customer Success Manager)  

**Attendees (11/38):**  
Katrin Seidel, **Nigel Davies**, **Laura Müller**, **Tom Becker**, **Sofia Klein**, **Markus Feldmann**, **Elena Rossi**, **Peter Hoffmann**, **Anna Schmidt**, **Lars Jensen**, **Jasmin Weber**  

**Absent:** Jonas Albrecht, Mira Okafor, Arjun Patel, Kevin Lorenz, Marta Kowalczyk, Sofia Marquardt, Hannah Brückner, Соломія Луценко  

---

## 1. Company numbers (recurring)

- **ARR:** ~ €3.00 M (current month)  
- **Customers:** 146  

No change to report since the last All-Hands; the figures will be refreshed in the quarterly dashboard on the Handbook wiki.

---

## 2. Product & Releases  

### 2.1 Upcoming Release 4.6 (21 Jan 2025)  
- **Offline-Sync v2** – introduces a queue with automatic retries; aims to reduce sync failures on spotty networks.  
- **Mobile App 3.4** – UI refresh, new “quick-action” buttons for field technicians, and support for the new offline-sync queue.  

**Status:** Feature complete; QA sign-off expected by 15 Jan.  
**Next step:** Release notes will be drafted in Gitea and posted in the Handbook before the launch.

### 2.2 Ongoing Hiring & On-boarding  
- Two senior developers and one product designer are in the final interview stage (interviews scheduled for next week).  
- On-boarding checklist has been updated in the Handbook; onboarding buddies assigned for the next batch of hires.  

### 2.3 Voßkamp – Largest Reference Customer  
- Joint roadmap work continues on **VOSS-Control 3** (enhanced asset monitoring) and **Connect** (API gateway for third-party integrations).  
- Next technical sync with Voßkamp’s product team is set for 12 Jan; agenda will focus on API versioning and beta-testing timelines.

### 2.4 Past Event – Christmas Party 2024  
- The party on 06 Dec 2024 was well received; thank you to the organising committee (Laura, Tom, and Elena). Photos are now in the Handbook under “Company Events”.

---

## 3. People – Joiners & Leavers  

- **No departures** this month.  
- **New joiners:** None announced yet; the hiring pipeline is active (see 2.2).  

---

## 4. Kudos  

- **Sofia Klein** – praised for her rapid response to a critical ticket from Voßkamp; the client highlighted the “excellent communication” in their latest feedback survey.  
- **Peter Hoffmann** – thank you for the clean-up of old branches in Gitea; it reduced repository clutter and improved CI times.  

---

## 5. Q&A  

| Questioner | Question | Answer |
|------------|----------|--------|
| **Laura Müller** | Will the offline-sync queue be configurable per device (e.g., retry intervals)? | Yes. The queue settings will be exposed in the admin console; defaults will be 5 min retries, but admins can adjust per device profile. |
| **Tom Becker** | How will the new mobile UI affect our current training material? | The training team is updating the “Field Technician” module; the revised slides will be available in the Handbook by 10 Jan. |
| **Markus Feldmann** | Are we planning any extra capacity in Grafana for the upcoming release metrics? | We have provisioned an additional dashboard for Release 4.6 health; the ops team will enable it on 18 Jan. |
| **Anna Schmidt** | When can we expect the next update on the Voßkamp roadmap? | The next joint review is on 12 Jan; we’ll circulate the minutes and any revised timelines within 48 h after the meeting. |

---

## 6. Action Items  

| Owner | Action | Due |
|-------|--------|-----|
| **Katrin Seidel** | Publish the Release 4.6 notes in Gitea and link them from the Handbook. | 15 Jan |
| **Nigel Davies** | Draft a short customer-impact summary for Voßkamp’s roadmap updates and share with the sales team. | 13 Jan |
| **Laura Müller** | Coordinate the training material refresh for Mobile App 3.4. | 10 Jan |
| **Tom Becker** | Set up the new Grafana dashboard for release health monitoring. | 18 Jan |
| **HR (via the Handbook)** | Finalise onboarding checklist and assign buddies for the upcoming hires. | 20 Jan |

---

*Prepared by Nigel Davies – Customer Success Manager, Wartio GmbH*
