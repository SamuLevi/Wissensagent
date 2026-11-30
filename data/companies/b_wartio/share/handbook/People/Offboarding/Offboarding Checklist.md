# Offboarding Checklist  
**Last updated:** 2024-04-22 by Mireia Somoza – People & Office Manager  

---

> **Purpose**  
> This checklist ensures a smooth, compliant, and respectful exit for departing employees while protecting Wartio’s assets, data, and reputation. All steps must be completed **no later than the employee’s last working day** unless otherwise noted.

---

## 1. Notice & Administrative Formalities  

| Action | Owner | Deadline | Notes |
|--------|-------|----------|-------|
| Receive written resignation or termination notice (incl. start date of notice period) | Direct manager / HR (Peoplebase) | Day 0 (receipt) | Verify compliance with **Arbeitszeitgesetz (ArbZG)** and **Bürgerliches Gesetzbuch (BGB)** regarding notice periods. |
| Record notice in Peoplebase and trigger off-boarding workflow | HR | Day 0 | Attach resignation letter or termination decision. |
| Calculate final salary, accrued vacation, and any bonus payouts (Entgeltfortzahlungsgesetz, Bundesurlaubsgesetz) | Payroll | Within 5 working days | Include statutory vacation payout per **BUrlG**. |
| Issue **Arbeitszeugnis** (reference letter) – “qualified” if requested | Direct manager & HR | No later than 3 weeks after last day (per § 630 BGB) | Use standard template, sign by department head. |
| Schedule exit interview (optional but recommended) | HR | Within first week of notice period | Document feedback in Peoplebase for continuous improvement. |

---

## 2. Knowledge Transfer & Handover  

| Action | Owner | Deadline | Details |
|--------|-------|----------|---------|
| Create Handover Document (project status, open tickets, key contacts, passwords (if any) – **never** share plain passwords) | Departing employee | **Day - 2** of last week | Store in **Handbook wiki** under `offboarding/handover-templates`. |
| Review handover with successor or team lead | Manager & Successor | **Day - 1** of last week | Sign-off required in Peoplebase. |
| Update internal trackers (e.g., sprint boards, CRM) to reflect ownership change | Employee & Manager | Ongoing, completed by last day | Ensure no “orphaned” items remain. |

---

## 3. Access Revocation (Same-Day)  

All access must be revoked **on the employee’s last working day**, preferably **by 12:00 pm** to limit exposure.  

| System | Access Type | Revocation Method | Owner |
|--------|------------|-------------------|-------|
| **SSO (Single Sign-On)** | All corporate apps | Disable user in Azure AD / IdP | IT Security |
| **Gitea** (code repository) | Git read/write, repo admin | Remove from all groups, rotate repository deploy keys | DevOps |
| **Dealbook CRM** | Customer data, sales pipelines | Delete user, reassign records | Sales Ops |
| **Tracker** (issue/Project tracker) | Tickets, comments | Reassign open tickets, archive account | Project Management |
| **Vaultkey** (password manager) | Shared vaults, secret entries | Remove from all vaults, generate new master passwords for any shared vaults they accessed | IT Security |
| **DeviceHub** (MDM) | Mobile device management | Mark device as “Returned”, wipe remote | IT Operations |
| **Parley** (chat) | Channels, direct messages | Remove from all workspaces, export chat logs for compliance if needed | HR & IT |
| **Peoplebase** (HR tool) | Personal data, reports | Deactivate account, retain data per GDPR retention policy | HR & Data Protection Officer |

> **Compliance tip:** Document every revocation step in Peoplebase (audit trail) to satisfy **GDPR/DSGVO** and **BDSG** requirements.

---

## 4. Asset Return  

| Asset | Expected Condition | Return Procedure | Owner |
|-------|--------------------|------------------|-------|
| Laptop / Desktop | Clean, no personal data | Verify with **DeviceHub** that device is logged as “Returned” and initiate remote wipe | IT Operations |
| Mobile phone / Tablet | Charged, no SIM | Collect, deactivate SIM, wipe data | IT Operations |
| External monitor, docking station, peripherals | Clean, functional | Check against inventory list | Office Management |
| Security badge / Access card | Undamaged | Return to Reception/Facilities | Reception |
| Company credit card / expense account | No pending claims | Close account in finance system | Finance |
| Any other company-owned software licences (e.g., Adobe, Office 365) | N/A | Re-assign or deactivate | IT Licensing Owner |

All assets must be logged in **DeviceHub** and signed off by the employee and the receiving party.

---

## 5. Final HR & Legal Steps  

1. **Data Privacy Confirmation**  
   - Ensure all personal data is retained only as long as required by **GDPR** (e.g., contracts, tax documents).  
   - Delete or anonymise any unnecessary personal data from internal systems.  

2. **Confirmation of Non-Compete / Confidentiality** (if applicable)  
   - Remind employee of ongoing obligations under employment contract and **TDDDG** (if they handled trade-secret data).  

3. **Final Payroll & Tax Documents**  
   - Issue **Lohnsteuerbescheinigung** and any outstanding payslips within the statutory period.  

4. **Exit Survey (optional)**  
   - Send link via **Parley** or email; store responses anonymously in Peoplebase for analysis.  

5. **Farewell**  
   - Arrange a brief virtual/in-person goodbye (team lunch, coffee break) – optional but encouraged to maintain a positive employer brand.  

---

## 6. Checklist Summary (For Quick Reference)

- [ ] Notice received & recorded in Peoplebase  
- [ ] Final salary & vacation payout calculated  
- [ ] Arbeitszeugnis drafted & signed  
- [ ] Handover document created & approved  
- [ ] All system accesses revoked (SSO, Gitea, Dealbook, Tracker, Vaultkey, DeviceHub, Parley, Peoplebase)  
- [ ] Assets returned and logged in DeviceHub  
- [ ] Personal data handled per GDPR/BDSG  
- [ ] Final payroll & tax documents issued  
- [ ] Exit interview conducted (if applicable)  
- [ ] Farewell organized  

---

**Remember:** A thorough off-boarding process protects both the departing employee and Wartio. If you have questions, contact the People & Office team via **Parley** or email people@wartio.example.  

---
