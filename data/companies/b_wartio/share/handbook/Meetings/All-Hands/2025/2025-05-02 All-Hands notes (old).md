# Wartio All-Hands – 02 May 2025  

**Date:** Friday, 02 May 2025  
**Host:** Jonas Albrecht  
**Notes:** Sofia Marquardt (Head of Product)  
**Attendance:** 39 / 40 (in-office & remote) – **Absent:** Ralf-Peter Krause  

---

## Agenda  

1. Reminder – no customer data in public AI chat tools (already communicated on 22 Apr)  
2. Upcoming release 4.8 – API v2, webhooks & pagination; deprecation of API v1  
3. New Head of Security – Elif Yıldız (starts 01 Jun)  
4. New Marketing Manager – Остап Міщенко (joined 29 Apr)  
5. Ongoing hiring & onboarding  
6. Follow-up of March sync outage – communications, credits, action items  
7. People updates – departure of Mireia Somoza  
8. Kudos & Q&A  

---

## 1. Reminder – No customer data in public AI chat tools  

* Re-iterated the policy issued on 22 Apr 2025.  
* All product and support teams must use internal tools (Gitea, Dealbook CRM, the Handbook wiki) when discussing real customer information.  
* Quick poll showed 100 % awareness among attendees.  

---

## 2. Release 4.8 – API v2 (Launch 27 May 2025)  

* **Key features:**  
  * Webhooks for real-time event delivery.  
  * Pagination on list endpoints (standard `limit`/`offset`).  
  * Improved error handling and documentation in the Handbook wiki.  
* **Deprecation plan:** API v1 will be sunset on **31 Dec 2026**.  
  * Existing customers will receive migration guides by early June.  
  * A banner will appear in the developer portal from 1 Jun.  
* **Readiness:** QA sign-off received on 24 Apr; staging environment open for partner testing.  

---

## 3. Head of Security – Elif Yıldız  

* Starts on **01 Jun 2025** in the Leipzig office.  
* Will report to the CTO and sit in the Security (SEC) squad.  
* Immediate focus: finalising the incident-response playbook and reviewing third-party risk in our SaaS stack.  

---

## 4. Marketing Manager – Остап Міщенко  

* Joined the GTM team on **29 Apr 2025** (Leipzig).  
* First tasks: refresh the product positioning deck and coordinate the upcoming release-4.8 launch webinar.  

---

## 5. Hiring & Onboarding  

* Two senior engineers and one Customer Success Manager are in the final interview stage.  
* Onboarding checklist has been updated in the Handbook wiki to include the new security onboarding flow.  
* Buddy system: every new hire is paired with a senior teammate for the first 30 days.  

---

## 6. March Sync Outage – Follow-up  

* **Customer communication:** All affected Enterprise accounts received an apology email on 02 Apr; follow-up call scheduled for next week.  
* **Credits:** Credits totaling €12 k have been issued (see Dealbook CRM).  
* **Post-mortem actions:**  
  * Grafana dashboards now include a latency alert for the sync service.  
  * Runbooks updated in the Handbook wiki with a step-by-step recovery procedure.  
  * Quarterly tabletop exercise to be scheduled by end of Q2.  

---

## 7. People Update – Mireia Somoza  

* Mireia (People & Office Manager) will leave Wartio, last day **20 May 2025**.  
* Transition plan:  
  * HR handover to Jonas Albrecht (interim) until a replacement is hired.  
  * Office logistics (lease, supplies) are being documented in the Handbook wiki.  

---

## 8. Kudos  

* **Jonas Albrecht** – excellent facilitation of the Q2 OKR review.  
* **Elif Yıldız** – for the swift security audit of the new webhook endpoint.  
* **Остап Міщенко** – for the creative draft of the upcoming release teaser.  

---

## Q&A  

| Question (by) | Question | Answer |
|---------------|----------|--------|
| **Laura Becker** | Will existing API v1 customers have a grace period after the 31 Dec 2026 sunset? | Yes – we will keep a read-only mode for 30 days post-sunset to allow any final data pulls. |
| **Martin Schiller** | How are we handling the sync-outage alerts in Grafana now? | A new alert rule triggers at > 5 min latency and sends a Chat notification to #dev-ops and #security. |
| **Nina Hoffmann** | When will the new security playbook be shared company-wide? | The draft will be posted in the Handbook wiki by 15 May; a short walkthrough will follow in the next security town-hall. |
| **Thomas Weber** | Are there any changes to the onboarding timeline for the new hires? | No major changes; we are adding a 1-hour security intro on day 2 for all new engineers. |

---

## Action Items  

| Owner | Action | Due |
|-------|--------|-----|
| **Jonas Albrecht** | Publish the API v2 migration guide in the Handbook wiki. | 10 May |
| **Elif Yıldız** | Finalise incident-response playbook and circulate for review. | 15 May |
| **Остап Міщенко** | Prepare release 4.8 webinar agenda and speaker list. | 22 May |
| **HR (temporary – Jonas)** | Complete handover of People & Office duties from Mireia. | 20 May |
| **Product Team** | Add pagination examples to the API documentation. | 05 May |
| **Ops** | Schedule quarterly tabletop exercise on sync outage recovery. | 30 Jun |

---  

*Company numbers (ARR ≈ €3.20 M, 154 customers) remain unchanged and are reflected in the quarterly dashboard.*
