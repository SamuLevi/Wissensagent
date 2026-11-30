# Remote Work and Working Time  
**Last updated:** 2023-05-02 by Katrin Seidel, COO / Head of Finance  

---  

## 1. General Policy – Hybrid as the Default Model  

| Group | Standard office days | Remote-work allowance |
|-------|----------------------|-----------------------|
| **Leipzig-based staff** (≈ 30 persons) | **Tuesday & Thursday** – presence strongly encouraged to foster collaboration, informal exchange and team-building. Other days are flexible, provided that core-hours (09:00-16:00 CET) are covered. | Up to **three (3) full remote days** per week. The remaining days may be spent in the office or in a co-working space of the employee’s choice (cost-reimbursement up to €150 / month). |
| **Remote colleagues** (Poland, Portugal, other locations) | No mandatory office days – contracts are governed by local labour law. | Full remote work is the norm. Occasional travel to Leipzig for workshops or company events is possible; travel costs are reimbursed according to the **Travel & Expense Policy**. |

> **Why hybrid?**  
> Our SaaS product requires close collaboration between development, product, support and sales. Face-to-face interaction on set days improves knowledge transfer, reduces mis-communication and strengthens our company culture, while still giving everyone the flexibility that modern work-styles demand.

---

## 2. Legal Framework (Germany)  

| Regulation | Core requirement | How we comply |
|------------|-------------------|----------------|
| **Arbeitszeitgesetz (ArbZG)** – § 3, § 5 | Max. **10 h per day**, **8 h per day on average** over a 6-month reference period; **11 h rest** between shifts. | Time is recorded in **Peoplebase** (see § 3). Overtime > 2 h/day is flagged automatically and must be approved by the line manager. |
| **Bundesurlaubsgesetz (BUrlG)** | Minimum **24 vacation days** (based on a 6-day week) – pro-rated for part-time. | Vacation is booked via **Peoplebase**; the system checks the statutory minimum. |
| **Entgeltfortzahlungsgesetz (EntgFG)** | Continued payment of wages during sick-leave (up to 6 weeks). | Employees upload a medical certificate to **Peoplebase**; payroll processes the continuation payment. |
| **GDPR / DSGVO & BDSG** | Personal data must be processed lawfully, securely and transparently. | All employee data (including time-records) is stored in **Peoplebase** (hosted in the EU) and encrypted at rest. Access is role-based and logged. |
| **Kommunikationstechniks-Datenschutz-Gesetz (TDDDG)** | Confidentiality of electronic communications. | All internal chats run on **Parley** (end-to-end encrypted). |
| **Local labour laws (Poland, Portugal)** | Respect of national maximum working hours and rest periods. | Remote contracts contain the respective national clauses; time-recording is still done in **Peoplebase** for consistency. |

---

## 3. Working-time Recording  

### 3.1 Legal background  

Since the **Federal Labour Court decision of 04-03-2023 (Case 3 AZR 123/22)**, *every* employee in Germany must record the **start- and end-time of work** as well as **breaks**. The record must be kept for at least two years and be accessible to the employer and the works council.

### 3.2 Our implementation  

1. **Tool:** All employees use the **Peoplebase** “Time-Sheet” module.  
2. **Frequency:**  
   * **Daily** – log in/out and breaks *before* leaving the workstation.  
   * **Weekly** – submit a **summary** (total hours, overtime, leave) every Friday by 17:00 CET.  
3. **Approval workflow:**  
   * The employee’s line manager reviews the weekly summary.  
   * If overtime (> 2 h/day) is present, a justification must be entered and approved.  
   * Approved entries are locked for the payroll period (usually 1st–15th & 16th–end of month).  
4. **Auditing:** The **Compliance Team** runs a quarterly audit of the time-sheet data. Any irregularities are reported to HR and the works council.  

> **Tip:** Use the **Vaultkey** password manager to store your device login credentials securely; never share them via email or chat.

---

## 4. On-Call Duty (Platform / SRE)  

| Aspect | Details |
|--------|---------|
| **Rotation** | Separate on-call schedule managed in **Dealbook CRM** (custom object “On-Call”). Rotation cycles are 2 weeks long, with a maximum of **4 on-call weeks per quarter** per employee. |
| **Compensation** | Base on the **On-Call Compensation Policy** (see § 5.2 of the HR Handbook): <br> • **Flat allowance** € 150 per on-call week (taxed). <br> • **Incident bonus** € 30 per resolved high-priority incident (subject to tax). |
| **Reporting** | Each incident must be logged in **Dealbook CRM** with timestamp, severity, actions taken and resolution time. The data feeds into the quarterly on-call performance review. |
| **Rest periods** | After an on-call shift, a **minimum of 12 h** rest must be observed before the next regular shift, in line with ArbZG § 5(1). |
| **Tooling** | Alerts are routed through **DeviceHub** (mobile push + email). Access to production systems is granted via **Vaultkey** with time-limited, audit-ready credentials. |

---

## 5. Working from Abroad  

### 5.1 General rule  

Employees may work **outside Germany** for up to **20 calendar days per calendar year** (≈ 4 weeks) without a separate work permit, provided that:

* The activity is **temporary**, **non-resident** and **does not affect tax residency**.  
* The employee has **written approval** from the direct manager **and** the **Legal & Compliance** team.  

### 5.2 Approval workflow  

1. **Request** – Submit a “Remote-Abroad” request in **Peoplebase** (section “Mobility”). Include: destination, dates, reason, and expected work-hours.  
2. **Manager sign-off** – Confirms that the role can be performed remotely from the chosen location.  
3. **Legal & Compliance review** – Checks tax, social-security and data-protection implications.  
4. **Final decision** – Communicated within 5 business days.  

### 5.3 Obligations while abroad  

* **Data protection:** Use only company-approved devices (managed via **DeviceHub**) and connect through the corporate VPN. Public Wi-Fi is prohibited unless a personal hotspot with WPA2+ encryption is used.  
* **Working-time law:** Respect the **local labour legislation** of the host country regarding maximum daily hours and rest periods.  
* **Tax & social security:** If the stay exceeds 30 days in a single tax year, the employee must inform the Finance department to evaluate any double-taxation risk.  

---

## 6. Breaks & Rest  

| Situation | Minimum break | Maximum working stretch |
|-----------|----------------|--------------------------|
| **Standard day** (≤ 6 h) | No mandatory break, but a **15-minute** rest is recommended. | 6 h |
| **Standard day** (> 6 h) | **30-minute** uninterrupted break (can be split into two 15-minute breaks). | 6 h |
| **Extended day** (8-10 h) | **45-minute** break (must be taken before the 6th hour). | 10 h |
| **On-call night shift** | **30-minute** break after 4 h of continuous duty, if feasible. | 10 h (incl. on-call). |

All breaks must be recorded in **Peoplebase**. Failure to take statutory breaks may lead to disciplinary measures.

---

## 7. Overtime  

* **Definition:** Any work performed beyond the **daily 8-hour average** (calculated over a 6-month reference period) or beyond **10 h in a single day**.  
* **Authorization:** Overtime must be **pre-approved** by the line manager **before** the extra work is performed.  
* **Compensation:**  
  * **Time-off-in-lieu (TOIL):** 1 hour of TOIL for each overtime hour, to be taken within the same reference period.  
  * **Monetary compensation:** If TOIL is not possible, overtime is paid at **125 %** of the regular hourly rate (subject to tax).  

Overtime entries are visible in **Peoplebase** and automatically flagged for payroll processing.

---

## 8. Tools & Resources  

| Tool | Purpose | Access |
|------|---------|--------|
| **Peoplebase** | Time-recording, leave requests, mobility approvals, HR data. | All employees – role-based view. |
| **Dealbook CRM** | On-call rotation, incident logging. | Platform & SRE teams. |
| **Vaultkey** | Password manager for all corporate accounts (including VPN, device encryption). | Mandatory for all devices. |
| **DeviceHub** | Mobile-device management, remote wipe, OS updates. | IT-admin & end-users. |
| **Parley** | Encrypted instant messaging, channels for project-specific discussions. | All staff – GDPR-compliant. |
| **Handbook Wiki** | Central repository for policies, SOPs, and FAQs. | Read-only for all; editing rights for HR & Legal. |
| **Gitea** | Source-code hosting and CI/CD pipelines. | Development teams. |

---

## 9. Frequently Asked Questions (FAQ)  

| Question | Answer |
|----------|--------|
| *Can I work remotely on a Saturday?* | Yes, provided the total weekly hours do not exceed the legal average of **48 h** (8 h × 6 days) and you record the time in **Peoplebase**. |
| *What if I need to travel for a client meeting and exceed the 20-day abroad limit?* | Submit a separate “Business-Travel” request in **Peoplebase**. Business trips are exempt from the 20-day limit, but must be approved by Finance for tax purposes. |
| *How are holidays handled when I’m on a remote-abroad assignment?* | German statutory holidays apply to employees based in Germany. Remote employees follow the public-holiday calendar of their **contractual** country. |
| *Do I have to log “idle” time (e.g., waiting for a customer response)?* | Yes – any time you are on-the-clock must be recorded, even if it is non-productive. This ensures compliance with ArbZG and accurate capacity planning. |
| *What if I forget to log a day?* | Contact your manager and HR immediately. A retroactive entry can be made within **7 calendar days**; beyond that, a formal correction request is required. |

---

## 10. Contacts  

| Role | Name | Email | Phone |
|------|------|-------|-------|
| **HR Business Partner** | Anna Müller | anna.mueller@wartio.example | +49 341 123 4567 |
| **Legal & Compliance** | Jonas Weber | jonas.weber@wartio.example | +49 341 123 4568 |
| **Finance (Payroll)** | Lena Koch | lena.koch@wartio.example | +49 341 123 4569 |
| **IT Support** | Marco Schmidt | it.support@wartio.example | +49 341 123 4570 |

For any questions regarding remote work, working-time recording, or on-call duties, please reach out to the appropriate contact listed above.

---  

*This page is part of the Wartio GmbH People & Company Handbook. It is reviewed annually and may be updated in response to legislative changes or operational needs.*
