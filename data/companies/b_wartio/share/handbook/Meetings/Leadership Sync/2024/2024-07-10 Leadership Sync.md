# Leadership Sync – 10 July 2024  

**Attendees:** Jonas Albrecht (CEO), Mira Okafor (CTO), Katrin Seidel (COO/Head of Finance), Tobias Lang (Engineering Manager), Hannah Brückner (Support Lead)  
**Absent:** Sofia Marquardt, Daniel Voigt  
**Notes by:** Katrin Seidel  

---  

### 1. Incident INC-2024-06 (duplicate work orders from alarm rules – sev 3)  
- Root cause identified: alarm rule logic in Gitea integration produced duplicate payloads.  
- Fix deployed on 2024-06-22; monitoring in Grafana shows no further duplicates.  
- **Decision:** Add a post-deployment verification step for all alarm-rule changes. *(Owner: Mira Okafor)*  

### 2. Summer Party 2024 (held 5 July)  
- Venue: Leipzig Riverside; 45 staff attended.  
- Positive feedback on food and informal networking.  
- **Decision:** Capture photos in the Handbook wiki and add a short “Summer 2024” entry for future reference. *(Owner: Hannah Brückner)*  

### 3. Hiring & Onboarding - Open positions: 2 Backend Engineers, 1 Customer Success Manager.  
- Current pipeline: 8 candidates in Dealbook CRM, 3 interviews scheduled for next week.  
- Onboarding checklist updated in the Handbook; need to add “first-day Chat channel intro” step.  
- **Decision:** Tobias Lang to pilot the new checklist with the next hire and report back. *(Owner: Tobias Lang)*  

### 4. Support Load - Issue: many incomplete reports; manual triage of support@ emails into the tracker remains time-consuming.  
- Proposal: implement a simple form in Dealbook CRM to capture required fields before ticket creation.  
- **Decision:** Hannah Brückner to draft the form spec and run a two-week trial. *(Owner: Hannah Brückner)*  

### 5. Recurring Items  

- **Pipeline & Renewals** (qualitative)  
  - ARR now ≈ €2.67 M across 133 customers.  
  - Renewals for Q3: focus on the top-10 accounts; Jonas to lead outreach.  

- **Engineering Status & Incidents** (qualitative)  
  - No new high-severity incidents since June.  
  - Continue weekly health-check dashboards in Grafana.  

- **Customer Escalations** (qualitative)  
  - Two escalations this month; both resolved within SLA.  
  - Plan to review escalation workflow in next month’s Ops review.  

- **Cash & Budget** (qualitative)  
  - Current burn rate aligns with Q2 forecast.  
  - No budget adjustments needed at this stage.  

---  

**Next sync:** Wednesday, 17 July 2024.
