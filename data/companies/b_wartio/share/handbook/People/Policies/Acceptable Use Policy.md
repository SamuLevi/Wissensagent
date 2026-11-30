# Acceptable Use Policy (IT Usage)  
**Last updated:** 2024-03-18 – *Mira Okafor, CTO & Co-founder*  

---

## 1. Purpose & Scope  

This Acceptable Use Policy (AUP) defines the rules for using Wartio GmbH’s **IT resources**. It applies to all employees, contractors, interns, temporary staff, and third-party service providers who have access to:

| Resource | Examples |
|----------|----------|
| **Company-issued devices** | Laptops, desktop PCs, smartphones, tablets, monitors, docking stations |
| **Corporate accounts** | Email (Mailprogramm), cloud services (Gitea, Dealbook CRM, Handbook wiki, Peoplebase, Vaultkey, DeviceHub, Parley), VPN, internal network shares |
| **Cloud-based tools** | All SaaS platforms listed above plus any future services approved by the IT Steering Committee |
| **Physical infrastructure** | Office network, Wi-Fi, printers, meeting-room equipment |

The policy covers **all usage**—both work-related and private—while on- or off-site, provided the resource remains under Wartio’s control (e.g., a company laptop used at home).

---

## 2. General Principles  

1. **Security first** – All actions must protect the confidentiality, integrity, and availability of Wartio’s information assets, in line with ISO 27001 (Annex A.9-A.13) and applicable German legislation (GDPR/DSGVO, BDSG, TDDDG).  
2. **Least privilege** – Access rights are granted only to the extent necessary for the holder’s role.  
3. **Accountability** – Every user is responsible for the actions performed under their credentials.  
4. **Transparency** – Wartio may monitor usage for security, compliance, and operational purposes, but never for performance appraisal or disciplinary monitoring without prior notice.

---

## 3. Account Management & Authentication  

### 3.1 Single Sign-On (SSO) & MFA  

* All corporate accounts are federated through the **Wartio SSO portal**.  
* **Multi-factor authentication (MFA)** is mandatory for every login, regardless of device or location. Accepted factors: authenticator app (e.g., Softwarehersteller Authenticator), hardware token, or FIDO2 security key.  
* Exceptions are only possible with a written approval from the Chief Information Security Officer (CISO) and must be documented in Peoplebase.

### 3.2 Passwords & Secret Storage  

* **Vaultkey** is the exclusive password manager for all passwords, API keys, certificates, and other secrets.  
* Users must **never** store credentials in plain text (e.g., notes, spreadsheets, personal password managers) or embed them in code repositories, emails, or chat messages.  
* Passwords must meet the complexity rules defined in the **Password Policy** (minimum 12 characters, mix of upper/lower case, numbers, special characters).  
* Shared Vaultkey folders may be created **only** for legitimate business purposes and must be approved by the team lead and the CISO.

### 3.3 Account Lifecycle  

| Event | Action |
|-------|--------|
| New hire | Account provisioning via Peoplebase; MFA enrollment required on day 1 |
| Role change | Access rights review within 5 business days; unnecessary privileges revoked |
| Termination / contract end | Immediate revocation of all accounts; device return and data wipe per DeviceHub policy |
| Inactive account (≥ 90 days) | Automatic lockout; re-activation requires manager approval and MFA reset |

---

## 4. Device Management (DeviceHub)  

### 4.1 Standard Configuration  

* All company devices are enrolled in **DeviceHub**.  
* Devices must have **full-disk encryption** (BitLocker for Windows, FileVault for macOS, LUKS for Linux).  
* **Screen lock** must activate after **no more than 5 minutes** of inactivity, requiring MFA to unlock.  
* Operating system and approved application patches must be applied **within 14 days** of release. DeviceHub automatically pushes updates; users must not postpone them beyond this window without documented justification.

### 4.2 Software Installation  

* Only software from the **Approved Software List** (maintained in the Handbook wiki) may be installed on production-grade devices.  
* Installation of unapproved software requires a **Change Request** submitted through Peoplebase, reviewed by the IT Steering Committee, and signed off by the CISO.  
* Personal devices (BYOD) may be used for limited, non-production tasks **only** after registration in DeviceHub and compliance with the same encryption and lock-screen standards.

### 4.3 Device Loss / Theft  

* Report any loss or theft **immediately** to security@wartio.example and the IT Helpdesk.  
* The device will be remotely wiped via DeviceHub as soon as possible.  
* Users must cooperate with any subsequent investigation and provide a written statement within 48 hours.

---

## 5. Acceptable Private Use  

* Limited personal use of company devices is permitted **provided** it does not interfere with work duties, consume disproportionate resources, or violate any part of this policy.  
* Acceptable examples: checking personal email, browsing news sites, occasional streaming of music or video during breaks, using **Parley** for personal messaging with non-company contacts (no sharing of confidential data).  
* Prohibited private activities: running cryptocurrency miners, participating in illegal activities, installing games or other software not on the Approved List, or using the device as a hotspot for non-business purposes without prior approval.

---

## 6. Prohibited Actions  

| Category | Prohibited Behavior | Rationale |
|----------|---------------------|-----------|
| **Account Sharing** | Sharing login credentials, MFA tokens, or Vaultkey entries with anyone not explicitly authorized. | Violates least-privilege principle and auditability. |
| **Unapproved Software** | Installing, testing, or executing software on production systems without a Change Request. | Introduces malware, incompatibility, or security gaps. |
| **Data Exfiltration** | Forwarding, copying, or emailing customer data to personal email accounts, cloud storage, or any non-approved platform. | Breaches GDPR/DSGVO, BDSG, and contractual obligations. |
| **Secrets in Communication Channels** | Posting passwords, API keys, certificates, or other secrets in **Parley**, email, or any Git repository (including Gitea). | Increases risk of credential leakage. |
| **Tampering with Security Controls** | Disabling disk encryption, screen lock, automatic updates, or any security agent deployed by DeviceHub. | Undermines compliance with ISO 27001 controls A.9-A.13. |
| **Misuse of Customer Data** | Using customer data for personal analysis, marketing, or any purpose not expressly authorized by the customer contract. | Violates confidentiality clauses and data protection law. |
| **Illegal Content** | Storing, transmitting, or accessing illegal, hateful, or harassing content on any Wartio resource. | Contravenes German criminal law and company values. |

Violations may trigger disciplinary action up to and including termination, as well as civil or criminal liability.

---

## 7. Handling Customer Data  

1. **Approved Systems Only** – Customer data may be stored, processed, or transmitted **exclusively** within the following approved platforms:  
   * Dealbook CRM (encrypted at rest & in transit)  
   * Gitea (private repositories with branch-level protection)  
   * Handbook wiki (access-controlled)  
   * Vaultkey (for storing encryption keys or tokens)  

2. **Data Classification** – All customer data is classified as **Confidential**. Labeling in the Handbook wiki and Dealbook CRM is mandatory.  

3. **Transmission** – When moving data between systems, use only **TLS 1.2+** encrypted channels. Email attachments containing customer data must be encrypted with PGP or sent via the secure file-share function in Dealbook CRM.  

4. **Retention & Deletion** – Follow the **Data Retention Schedule** in the GDPR compliance handbook. When the retention period expires, data must be securely deleted (cryptographic erasure for backups).  

5. **Access Review** – Quarterly access reviews are performed by the CISO. Any unnecessary access to customer data must be revoked immediately.

---

## 8. Secrets Management  

* **Never** commit secrets (passwords, API keys, certificates, JWTs) to any Git repository, even in private branches.  
* Use **Vaultkey** for secret storage and retrieve them programmatically via its API (with short-lived tokens).  
* When a secret is suspected to be compromised, rotate it **immediately** and record the incident in Peoplebase.  

---

## 9. Incident Reporting  

* Any actual or suspected security incident—including lost devices, phishing attempts, malware detections, unauthorized access, or policy violations—must be reported **without delay** to **security@wartio.example**.  
* The initial report should include:  
  * Date & time of the event  
  * Affected asset(s) (device ID, account name, etc.)  
  * Description of what happened  
  * Immediate actions taken (e.g., device lock, password change)  

The Security Team will acknowledge receipt within **1 hour** and initiate the incident response workflow defined in the **Incident Management Playbook**.

---

## 10. Monitoring & Privacy  

* Wartio conducts **security-focused monitoring** of network traffic, endpoint logs, and access logs to detect malicious activity, data leakage, and policy breaches.  
* Monitoring is performed by authorized personnel only and is logged for audit purposes.  
* **No performance, productivity, or personal-behavior monitoring** is carried out.  
* Employees are informed of the existence of monitoring through this handbook and the annual security awareness training.  

All monitoring activities comply with the German **Telecommunications Act (TDDDG)** and GDPR art. 32 (security of processing).

---

## 11. Enforcement & Consequences  

| Severity | Typical Response |
|----------|------------------|
| **Minor** (e.g., accidental sharing of a non-sensitive file) | Verbal warning, mandatory refresher training |
| **Moderate** (e.g., installing unapproved software on a non-production device) | Written warning, temporary restriction of system access, possible remediation plan |
| **Severe** (e.g., deliberate exfiltration of customer data, repeated violations) | Immediate suspension of access, formal investigation, possible termination, and legal action |

All disciplinary actions are documented in Peoplebase and are subject to the **German Employment Protection Act (ArbZG)** and **Termination Protection (KSchG)**.  

---

## 12. Alignment with ISO 27001  

This AUP implements the following ISO 27001 Annex A controls:

| ISO 27001 Control | How the AUP Addresses It |
|-------------------|--------------------------|
| **A.9 – Access Control** | MFA, least-privilege principle, account lifecycle management |
| **A.10 – Cryptography** | Mandatory disk encryption, TLS for data in transit, Vaultkey for secret storage |
| **A.12 – Operational Security** | Patch management (14-day window), approved software list, DeviceHub enforcement |
| **A.13 – Communications Security** | Secure channels for data transfer, prohibition of secret sharing in chat/email |
| **A.14 – System Acquisition** | Change request process for new software |
| **A.16 – Information Security Incident Management** | Defined reporting channel (security@), incident response workflow |
| **A.18 – Compliance** | GDPR/DSGVO adherence, monitoring limited to security purposes |

Regular internal audits verify compliance with both this policy and the ISO 27001 ISMS.

---

## 13. Review & Updates  

The Acceptable Use Policy is reviewed **annually** or whenever significant changes to technology, legal requirements, or business processes occur. Updates are approved by the **Executive Leadership Team** and communicated via the Handbook wiki and a dedicated announcement in Parley.

---

**Acknowledgement**  

All personnel must read, understand, and sign the electronic acknowledgment form in Peoplebase before gaining access to any Wartio IT resource. Failure to sign constitutes a breach of employment terms.  

---
