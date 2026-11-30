# Onboarding Checklist (Updated)  
**Last updated:** 2024-10-01 by Mireia Somoza – People & Office Manager  

> This checklist is the definitive guide for all new hires at Wartio GmbH. It consolidates legal requirements (ArbZG, BUrlG, EntgFG, GDPR/DSGVO, BDSG, TDDDG) and our internal security & tooling standards. Follow each step before the employee’s first working day and confirm completion in **Peoplebase**.

---  

## 1. Pre-Arrival (HR & Legal)

| ✅ | Action | Owner | Deadline |
|---|--------|-------|----------|
| | **Employment contract** signed, including probation, notice period, and data-processing clause (GDPR). | Peoplebase / Legal | 5 business days before start |
| | **Work permit / visa** (if applicable) verified. | Peoplebase | 5 business days before start |
| | **Tax & social-security registration** (ELStAM, Sozialversicherung). | Peoplebase | 3 business days before start |
| | **Confidentiality & IP agreement** uploaded to Peoplebase. | Peoplebase | 3 business days before start |
| | **Welcome email** with first-day agenda, building access request, and links to this handbook. | Peoplebase | 2 business days before start |

---

## 2. IT & Security Setup (DeviceHub & Vaultkey)

| ✅ | Action | Owner | Deadline |
|---|--------|-------|----------|
| | **Create user account** in Azure AD (email, SSO) and assign “Wartio-Employee” group. | DeviceHub admin | 2 business days before start |
| | **Provision laptop** (standard-issue macOS or Windows) with encrypted drive, pre-installed OS, and required software (VS Code, Docker, etc.). | DeviceHub | 2 business days before start |
| | **Enroll device** in Mobile Device Management (MDM) and verify compliance with TDDDG (auto-lock, encryption, remote wipe). | DeviceHub | 1 business day before start |
| | **Create Vaultkey entries** for the employee: personal password vault, 2-factor authentication (YubiKey or Authenticator app). | Security Team | 1 business day before start |
| | **Disable BYOD for admin accounts** – only company-issued devices may hold privileged credentials. | Security Team | Ongoing |
| | **Remove shared admin-password spreadsheet** – all privileged passwords are now stored exclusively in Vaultkey with audit logs. | Security Team | Completed (May 2023) |
| | **Grant access** to required SaaS tools (Gitea, Dealbook CRM, Handbook wiki, Parley) via groups in Azure AD. | DeviceHub | First day |

---

## 3. Workspace & Facilities (Office Leipzig)

| ✅ | Action | Owner | Deadline |
|---|--------|-------|----------|
| | **Assign desk & ergonomic chair**; update seating plan in the Handbook wiki. | Office Manager | First day |
| | **Issue building access card** (configured for 06:00-22:00). | Facilities | First day |
| | **Provide safety information** (fire-exits, first-aid, emergency contacts) per ArbZG. | Office Manager | First day |
| | **Add to internal mailing lists** (All-Hands, Team-Updates, Parley channels). | Office Manager | First day |

---

## 4. Legal & Compliance Orientation (30 minutes)

| ✅ | Topic | Owner |
|---|-------|-------|
| | **Data protection (GDPR/DSGVO & BDSG)** – rights, obligations, incident reporting. | Data-Protection Officer |
| | **Working-time law (ArbZG) & vacation entitlement (BUrlG)** – recording hours in Parley, request process. | HR |
| | **Compensation & benefits (EntgFG)** – payroll schedule, salary statements, equity (if applicable). | Finance |
| | **Security policies** – password hygiene, MFA, device usage, reporting of lost devices. | Security Team |
| | **Code of Conduct & anti-harassment** – reference the Handbook wiki. | People & Office Manager |

---

## 5. Tool-Specific Onboarding (First Week)

| ✅ | Tool | Owner | Notes |
|---|------|-------|-------|
| | **Gitea** – create personal repository, add SSH key from Vaultkey. | Development Lead | Follow the “Git workflow” guide. |
| | **Dealbook CRM** – import initial contacts, set up sales pipeline. | Sales Ops | Training session scheduled Day 2. |
| | **Handbook wiki** – grant edit rights to relevant sections. | Peoplebase | Encourage contributions. |
| | **Parley** – join team channels, set status, configure notifications. | Office Manager | Mobile app recommended. |
| | **Peoplebase** – complete personal data profile, emergency contacts, and upload ID documents. | HR | GDPR-compliant storage. |

---

## 6. Confirmation & Documentation

1. **Checklist sign-off** – the new hire and their manager sign electronically in Peoplebase.  
2. **HR file** – store the signed contract, tax forms, and GDPR consent in Peoplebase (encrypted).  
3. **IT audit** – Security Team confirms Vaultkey entries and MDM compliance; export a compliance report to the quarterly security review.  

---  

### Quick Reference Links
- **Peoplebase onboarding portal**: `  
- **Vaultkey password manager**: `  
- **DeviceHub MDM portal**: `  
- **Handbook wiki (Onboarding section)**: `  

---  

*If you have any questions or notice a missing step, please contact Mireia Somoza (people@wartio.example) or the Security Team (security@wartio.example).*

---
