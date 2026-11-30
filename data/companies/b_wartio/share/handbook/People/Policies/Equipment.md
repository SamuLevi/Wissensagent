# Equipment and Laptop Refresh  
**Last updated:** 2025-03-10 • **Author:** William Macedo, Finance Manager  

---  

## 1. Scope  

This page applies to all Wartio GmbH employees (full-time, part-time, and contractors) who are granted company equipment for work-related activities. The policies reflect German labour law (ArbZG, BUrlG, EntgFG), data-protection regulations (GDPR/DSGVO, BDSG, TDDDG) and our ISO 27001 certification requirements.

---  

## 2. Standard Equipment Package  

| Item | Description | Owner / Responsibility |
|------|-------------|------------------------|
| **Laptop** | 14-inch business-grade model (Intel i7, 16 GB RAM, 512 GB SSD) pre-installed with Windows 11, VPN client, Vaultkey, and mandatory security baseline. | Employee – care, transport, and secure use. |
| **Monitor** | Optional second 24-inch Full-HD monitor (company-approved). Request via Peoplebase if needed. | Employee – set up ergonomically. |
| **Keyboard & Mouse** | Wired or Bluetooth ergonomic set, approved by IT. | Employee. |
| **Headset** | Noise-cancelling USB headset for calls on Parley and external meetings. | Employee. |
| **Mobile Phone** *(if role-dependent)* | Business-grade smartphone with standard data plan. | Employee. |
| **Docking Station & Cable Kit** | USB-C dock, power adapter, HDMI/DisplayPort cable, and any required adapters. | Employee. |
| **Security Token** | YubiKey (or equivalent) for MFA on all critical services (Gitea, Dealbook CRM, etc.). | Employee – keep in a secure place. |

All equipment is procured through the **DeviceHub** system and recorded in **Peoplebase**. The initial hand-over is documented with a signed “Equipment Receipt” form stored in the employee’s digital HR file.

---  

## 3. Refresh Cycle  

### 3.1 General Rule  

- **Laptop refresh interval:** **4 years** from the date of initial issue.  
- The next refresh window for the current fleet is **March 2025** (i.e., laptops issued between March 2021 – February 2022 will be refreshed now).  

### 3.2 Refresh Process  

1. **Notification** – IT sends a personalised email (via Peoplebase) 30 days before the scheduled refresh, outlining the return and pick-up procedure.  
2. **Data Migration** – Employees must back up all work-related data to the company Cloudspeicher (or the approved Gitea repository) **no later than 7 days** after the notification. Personal data should be removed or transferred to a personal device.  
3. **Device Return** – The old laptop is collected by the DeviceHub logistics team. A “Return Confirmation” is signed in Peoplebase.  
4. **New Device Issuance** – The refreshed laptop is pre-configured with the latest security baseline, Vaultkey credentials, and required software. The employee signs the receipt again.  

### 3.3 Exceptions  

- **Role-specific needs** (e.g., heavy-weight development machines) may be refreshed earlier after approval from the line manager and the IT Security Lead.  
- **Medical or ergonomic reasons** may justify a different refresh schedule; a written request must be submitted to HR via Peoplebase.

---  

## 4. Home-Office Equipment Budget  

- Each employee receives a **once-off home-office allowance of €300** (gross) to purchase ergonomic accessories (e.g., external monitor, desk lamp, office chair).  
- The budget must be spent **within 12 months** of the employee’s first day of remote work.  
- Reimbursements are processed through the standard expense claim workflow in **Peoplebase**; receipts must be attached.  
- Unspent funds **do not roll over** and are forfeited after the 12-month period.  

---  

## 5. Return of Equipment at Off-boarding  

1. **Notification** – HR triggers the off-boarding checklist in Peoplebase 14 days before the last working day.  
2. **Equipment Collection** – All items listed in Section 2 must be returned to the central IT storage (address provided by DeviceHub).  
3. **Condition Check** – IT inspects items for damage beyond normal wear and tear. Costs for replacement or repair may be deducted from the final settlement, in line with the **Entgeltfortzahlungsgesetz (EntgFG)** and the employment contract.  
4. **Data Sanitisation** – All returned devices are wiped according to ISO 27001-aligned procedures before redeployment.  

---  

## 6. Lost, Stolen, or Damaged Devices  

| Incident | Immediate Action | Reporting Channel | Follow-up |
|----------|------------------|-------------------|----------|
| **Lost or Stolen** | 1. Secure any remaining data (e.g., remote wipe). 2. Change passwords for all services accessed from the device. | Email **security@wartio.example** *and* create a ticket in **Peoplebase** (category “Security – Lost Device”). | IT initiates remote lock/wipe via Vaultkey, logs the incident in the ISO 27001 risk register, and may issue a replacement device. |
| **Physical Damage** (non-functional) | Document the damage (photos) and submit a claim. | Peoplebase ticket (category “IT – Damaged Device”). | IT evaluates repair vs. replacement; costs are covered by Wartio unless caused by negligence. |
| **Minor Issues** (e.g., cracked screen) | Report to IT for assessment. | DeviceHub portal. | If covered under warranty, replacement is arranged at no cost to the employee. |

All incidents must be reported **within 24 hours** of discovery. Failure to do so may be considered a breach of the employee’s duty of care under the **Arbeitsschutzgesetz (ArbZG)**.

---  

## 7. Security & Compliance Requirements  

- **Vaultkey** must be used for all passwords and secret storage; sharing credentials outside the password manager is prohibited.  
- Laptops must be encrypted with BitLocker (or equivalent) and locked with a strong Windows password.  
- Devices must run the latest approved OS updates; IT enforces this via DeviceHub’s patch management.  
- When working remotely, employees must connect through the corporate VPN (configured automatically on the laptop).  
- Any personal devices used for work must be approved by IT and enrolled in the Mobile Device Management (MDM) solution; otherwise, they are **not** permitted to access Wartio resources.  

---  

## 8. Frequently Asked Questions  

**Q: Can I keep my old laptop as a personal device?**  
A: No. All company-issued laptops remain Wartio assets and must be returned at off-boarding or during a refresh.  

**Q: What if I need a larger monitor than the standard 24-inch?**  
A: Submit a request through Peoplebase; the manager and IT will evaluate based on role requirements and budget.  

**Q: I travel frequently and need a spare device.**  
A: Discuss with your line manager. A “spare laptop” can be allocated, but it must be logged in Peoplebase and returned when no longer needed.  

---  

## 9. Contacts  

- **IT Service Desk / DeviceHub:** it-support@wartio.example (via the DeviceHub portal)  
- **Security Incident Reporting:** security@wartio.example  
- **HR & Equipment Administration:** hr@wartio.example (Peoplebase)  

---  

*This page is part of Wartio GmbH’s internal People Handbook and is reviewed annually or whenever legislative changes occur.*
