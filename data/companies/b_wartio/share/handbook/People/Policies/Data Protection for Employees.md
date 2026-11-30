# Data Protection & GDPR – What You Need to Know  
**Last updated:** 2024-04-08 **Author:** Katrin Seidel, COO / Head of Finance  

---

## 1. Introduction  

Wartio GmbH processes a variety of personal data – both of our employees and of the customers whose systems we support. As a company that is ISO 27001-certified (since May 2024) and subject to German law (ArbZG, BUrlG, EntgFG, GDPR/DSGVO, BDSG, TDDDG), we must handle this data transparently, securely, and in full compliance with the EU General Data Protection Regulation (GDPR).  

This page explains:

1. **How we process employee data** (Art. 13 GDPR – information you are entitled to receive).  
2. **How you must handle customer personal data** (technical and organisational measures, reporting obligations, and contacts).  

All employees are required to read, understand, and apply the rules below in their daily work.  

---  

## 2. Employee Data – What We Collect & Why  

| Category | Purpose (Legal Basis) | Tools / Systems | Retention Period |
|----------|----------------------|-----------------|------------------|
| **Identity & contract data** (name, address, DOB, tax ID, bank details, contract type, start/end dates) | Employment contract, payroll, tax & social-security obligations (Art. 6 (1)(b) GDPR) | **Peoplebase** (HRIS) – primary repository; **Vaultkey** (password manager) for system credentials | Until 10 years after termination (tax & social-security law) |
| **Time & attendance** (working hours, overtime, leave, sick-days) | Workforce planning, statutory reporting, payroll (Art. 6 (1)(b)) | **DeviceHub** (device-based time-tracking) & **Peoplebase** | 3 years after the calendar year (Arbeitszeitgesetz) |
| **Performance & development** (KPIs, appraisals, training records) | Talent management, career development, legal compliance with Entgelt-Fortzahlungsgesetz (Art. 6 (1)(b)) | **Peoplebase**, **Handbook wiki** (training material) | 2 years after the review; training certificates 5 years |
| **Recruiting data** (CV, cover letter, interview notes, background checks) | Selection of candidates, compliance with anti-discrimination law (Art. 6 (1)(b)) | **Dealbook CRM** (candidate pipeline) | 6 months after the recruitment process, unless a contract is concluded (then merged into employee data) |
| **Security & access data** (login IDs, device IDs, VPN logs) | IT security, incident response, compliance with ISO 27001 (Art. 6 (1)(c) – legitimate interest) | **Vaultkey**, **DeviceHub**, **Parley** (chat logs for security alerts) | 12 months (log retention) |
| **Health & safety data** (accident reports, medical certificates) | Occupational safety, statutory reporting (ArbSchG) | **Peoplebase** (restricted view) | 5 years after the incident (or as required by law) |
| **Employee surveys & feedback** (pulse surveys, engagement scores) | Workplace improvement, legal obligation to monitor working conditions (Art. 6 (1)(c)) | **Handbook wiki** (anonymous survey tool) | Aggregated results kept indefinitely; raw data deleted after 12 months |

### 2.1 Your Rights (Art. 15-22 GDPR)  

- **Access** – You may request a copy of all personal data we hold about you.  
- **Rectification** – Incorrect data must be corrected without delay.  
- **Erasure** – Under certain conditions (e.g., data no longer needed) you can ask for deletion.  
- **Restriction** – You can limit processing in specific cases.  
- **Data portability** – You may receive your data in a structured, commonly used format.  
- **Objection** – You can object to processing based on legitimate interests, except where we have a compelling reason.  

To exercise any right, contact **people@wartio.example** (handled by Peoplebase). Requests are answered within one month, as required by GDPR.  

### 2.2 How We Protect Your Data  

- **Encryption at rest & in transit** (AES-256, TLS 1.3).  
- **Role-based access control** – Only HR, Finance, and authorised managers can view full employee records.  
- **Two-factor authentication** (2FA) via **Vaultkey** for all internal systems.  
- **Regular audits** – ISO 27001 internal audit every quarter; GDPR compliance check semi-annually.  
- **Data minimisation** – Only data necessary for the specific purpose is collected.  

---  

## 3. Customer Personal Data – Your Responsibilities  

Wartio processes personal data of our customers’ employees (technicians, contacts, end-users) when we provide SaaS support, maintenance, or consulting. This data is **controller-provided** – the customer remains the data controller, Wartio is the data processor.  

### 3.1 Scope of Customer Data  

| Data type | Typical source | Example |
|----------|----------------|---------|
| **Contact information** (name, email, phone) | Customer tenant admin | Technician who opens a support ticket |
| **System identifiers** (device IDs, IP addresses) | Customer’s asset inventory | Laptop used to access our SaaS |
| **Support logs** (ticket description, screenshots) | Customer-initiated tickets | Error report including personal details |
| **Usage metrics** (login timestamps, feature usage) | Our SaaS platform | Audit trail for compliance reporting |

### 3.2 Processing Agreements  

- Every customer signs a **Data Processing Agreement (DPA)** before onboarding. The DPA outlines:  
  - The categories of personal data we may process.  
  - The purpose (support, troubleshooting, usage analytics).  
  - Security measures (see § 3.4).  
  - Sub-processor list (currently: **Vaultkey**, **DeviceHub**, **Parley** – all GDPR-compliant).  

Keep a copy of each DPA in **Dealbook CRM** under the customer record.  

### 3.3 Access Rules – “Need-to-Know”  

1. **Ticket-based access only** – You may view a customer’s personal data **solely** while working on an active support ticket that references the data.  
2. **Reference ID** – Always note the ticket number (e.g., `TKT-2024-00123`) in any internal notes or communications.  
3. **No local copies** – Do **not** download, email, or copy customer personal data to personal devices, laptops, or external storage.  
4. **Read-only view** – In **Parley** and the SaaS admin console you have read-only access unless a change is required for resolution; any modification must be logged.  

### 3.4 Technical & Organisational Measures  

| Measure | Implementation | Who is responsible |
|---------|----------------|--------------------|
| **Encryption** | All customer data stored in our PostgreSQL cluster is encrypted at rest (AES-256). TLS 1.3 for all API traffic. | **DeviceHub** team |
| **Access control** | Role-based permissions; Support Engineers have access only to customers assigned to them. | **Peoplebase** (HR) & **DeviceHub** (IT) |
| **Logging & monitoring** | Every access to customer personal data is logged (user, timestamp, ticket ID). Logs retained 90 days for audit. | **Parley** security bot |
| **Secure workstations** | Company laptops are managed by **DeviceHub**, encrypted, and enforce 2FA via **Vaultkey**. | IT Operations |
| **Data deletion on ticket closure** | When a ticket is marked “Resolved” and the retention period (normally 30 days) expires, all attached personal data is automatically purged. | Automation script in **Dealbook CRM** |

### 3.5 Data Breach Reporting  

- **Internal deadline:** Any suspected breach of customer personal data must be reported **within 24 hours** to the internal Data Protection Officer (DPO) at **dpo@wartio.example**.  
- **Information to provide:**  
  - Date & time of detection.  
  - Nature of the breach (e.g., unauthorized access, loss of device).  
  - Categories and approximate number of affected records.  
  - Immediate remedial actions taken.  
- The DPO will assess the incident and, if required, notify the affected customer and the competent supervisory authority **within 72 hours** of becoming aware, as mandated by GDPR Art. 33.  

### 3.6 External DPO Contact  

If you have questions about a specific customer data request, a DPA clause, or a breach, you may also contact our external Data Protection Officer:  

```
Name: Dr. Eva Müller  
Email: eva.mueller@privacy-partner.example  
Phone: +49 30 123 456 78
```  

---  

## 4. Practical Tips for Everyday Work  

| Situation | Correct Action | Common Pitfall |
|-----------|----------------|----------------|
| **Answering a support ticket** | Open the ticket in **Dealbook CRM**, view the customer data **only** within the ticket view, reference the ticket ID in any internal chat. | Copy-pasting data into a personal email or Chat channel. |
| **Using a laptop for a support session** | Ensure the laptop is company-issued, encrypted, and logged into **Vaultkey**. Do not install any personal software. | Using a personal device or a USB stick to transfer logs. |
| **Leaving the office** | Lock your workstation, enable screen lock, and ensure the device is stored in the secure office area. | Walking away without locking, risking shoulder-surfing. |
| **Receiving a data-subject request from a customer** | Forward the request to **dpo@wartio.example**; do not reply directly. | Trying to answer the request yourself, potentially missing legal nuances. |
| **Seeing an unusual access log** | Report immediately to the DPO via **dpo@wartio.example**; include log excerpt. | Ignoring it, assuming it’s a false alarm. |

---  

## 5. Training & Acknowledgement  

- **Mandatory GDPR e-learning** – All employees must complete the “Data Protection Basics” module in **Peoplebase** within 30 days of hire and refresh annually.  
- **Quarterly refresher webinars** – Hosted by the DPO, covering new legal developments and internal policy updates.  
- **Acknowledgement** – After reading this page, sign the electronic acknowledgment in **Peoplebase** (Section “Policies → Data Protection”). This records your agreement to comply.  

---  

## 6. Contacts  

| Issue | Contact | Preferred channel |
|-------|---------|-------------------|
| General HR-related data queries | people@wartio.example | Email (Peoplebase) |
| Payroll & tax data | finance@wartio.example | Email |
| IT security & device issues | it-support@wartio.example | Ticket in **Dealbook CRM** |
| Data Protection Officer (internal) | dpo@wartio.example | Email (24 h response) |
| External DPO | Eva Müller – eva.mueller@privacy-partner.example | Email / Phone (urgent) |
| Legal & compliance | legal@wartio.example | Email (for contract-level questions) |

---  

## 7. Summary  

- We process employee data for HR, payroll, security, and development – always on a lawful basis and with strict retention limits.  
- Customer personal data may only be accessed when a support ticket justifies it, never copied to personal devices, and must be deleted after the defined retention period.  
- Any suspected breach must be reported within 24 hours to enable the mandatory 72-hour external notification.  
- Use the listed tools (Peoplebase, Dealbook CRM, Vaultkey, DeviceHub, Parley) as configured; do not deviate from the prescribed workflows.  

By following these guidelines you help keep Wartio compliant, trustworthy, and secure for both our employees and our customers.  

---  

*This page is part of the Wartio People/Company Handbook. It is reviewed annually or whenever relevant legislation changes.*
