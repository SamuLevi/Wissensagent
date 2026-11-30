**Wartio GmbH – IT-Policy (Revised)**  
*Last updated: 2024-11-15*  
*Author: Mira Okafor – CTO & Co-Founder*  

---  

### 1. Purpose & Scope  
This document defines the rules for the secure use of all IT resources at Wartio GmbH (hardware, software, cloud services, and data). It applies to every employee, contractor, and third-party partner who accesses company systems, regardless of location. The policy complies with German legislation (ArbZG, BUrlG, EntgFG, GDPR/DSGVO, BDSG, TDDDG) and our ISO 27001 certification.

### 2. General Principles  

| Principle | Requirement |
|-----------|-------------|
| **Confidentiality** | Access to data is granted on a need-to-know basis. |
| **Integrity** | All software must be kept up-to-date; tampering is prohibited. |
| **Availability** | Devices must be protected against loss/theft and backed up according to the Business Continuity plan. |
| **Accountability** | Every action on a company system can be traced to an individual user account. |

### 3. Authentication & Access  

| Item | Rule |
|------|------|
| **Two-Factor Authentication (2FA)** | Mandatory for all cloud services (Gitea, Dealbook CRM, Peoplebase, Vaultkey, DeviceHub, Parley). Use the company-approved authenticator app or hardware token. |
| **Password Management** | Store all passwords **exclusively** in the corporate password manager **Vaultkey**. Browser-saved passwords, plain-text files, or personal password managers are prohibited. |
| **Device Access** | Only devices enrolled in **DeviceHub** may access internal resources. Enrollment requires MDM registration, full-disk encryption, and up-to-date anti-malware. |
| **Privileged Access** | Requests for admin or elevated rights must be submitted via **Peoplebase** and approved by the CTO or designated delegate. Access is reviewed quarterly. |
| **Remote Access** | Use the company VPN with mandatory 2FA. Remote desktop tools are allowed only if they are approved and logged. |

### 4. Device Policy  

| Category | Rules |
|----------|-------|
| **Company-issued laptops** | Must be encrypted (BitLocker/ FileVault), locked with a strong password, and enrolled in DeviceHub. Lost or stolen devices must be reported within **4 hours** to IT. |
| **Bring-Your-Own-Device (BYOD)** | BYOD is **no longer permitted** for accessing production systems. If a personal device is required for occasional, low-risk tasks, it must be enrolled in DeviceHub, meet security standards, and be approved by IT. |
| **Mobile devices** | Smartphones/tablets used for work must run a supported OS version, have a PIN/biometric lock, and be enrolled in Mobile Device Management (MDM) via DeviceHub. |
| **Software installation** | Only software approved in the **Software Catalog** (maintained in the Handbook wiki) may be installed. Unauthorized installations are a security breach. |

### 5. Data Handling & Storage  

1. **Customer & employee data** must reside only in approved SaaS platforms (Dealbook CRM, Gitea, etc.) that are covered by our Data Processing Agreements.  
2. **Local storage** on laptops is allowed only for temporary work files; these must be synchronized to the encrypted cloud drive within 24 h and then deleted locally.  
3. **Backups** are performed nightly by the IT team and stored in the ISO-27001-certified backup vault. No manual backup copies are permitted.  

### 6. Communication & Collaboration  

- **Chat (Parley)** is the official channel for all work-related instant messaging.  
- **Email** must be used for formal communications and external correspondence.  
- **File sharing** must be done through approved services (e.g., Gitea repositories, Dealbook CRM attachments) – never via personal cloud accounts.  

### 7. Incident Reporting  

| Incident Type | Reporting Deadline | Contact |
|---------------|--------------------|---------|
| Lost/Stolen device | Within 4 hours | IT Support (it@wartio.example) |
| Suspicious email/phishing | Immediately | Security@wartio.example |
| Malware infection or system compromise | Immediately | IT & Security team |

All incidents are logged in **Peoplebase** and investigated according to the Incident Response Playbook (Handbook wiki).  

### 8. Compliance & Audits  

- Quarterly internal audits verify adherence to this policy and ISO 27001 controls.  
- Non-compliance may lead to disciplinary action up to termination, in line with the **Entgeltfortzahlungsgesetz** and **Arbeitszeitgesetz**.  

### 9. Review & Updates  

The IT-Policy is reviewed at least annually or whenever significant legal, technical, or business changes occur. Suggestions for improvement should be submitted through **Peoplebase** under “Policy Feedback”.  

---  

*For any questions or clarification, please contact the IT department or the CTO directly.*
