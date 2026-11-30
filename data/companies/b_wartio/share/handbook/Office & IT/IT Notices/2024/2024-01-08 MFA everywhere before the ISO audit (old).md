**Document:** MFA everywhere before the ISO audit  
**Date:** 2024-01-08  
**Author:** Mira Okafor – CTO & Co-founder  

---  

### Goal  
Ensure that multi-factor authentication (MFA) is enforced for **all** Wartio employees and service accounts **before** the upcoming ISO audit.

### Current State  

| User group | MFA method | Status |
|------------|------------|--------|
| Admins (infrastructure, platform) | Hardware security keys (Vaultkey) | Deployed to 100 % of admin accounts |
| All other employees | Authenticator app (TOTP) | Distributed to 78 % of users; remaining devices in transit |
| Service / integration accounts | Service-specific tokens (Vaultkey) | Pending final rollout |

### Action Items (to be completed by **31 January 2024**)  

1. **Complete Authenticator App rollout**  
   - Send reminder emails to the 22 % of users who have not yet installed the app.  
   - Provide step-by-step guide in the Handbook (section *Security → MFA*).  

2. **Enable SSO for internal tools**  
   - Integrate SSO with Gitea, Dealbook CRM, DeviceHub, Parley, Peoplebase, and the internal Handbook.  
   - Target go-live: **31 January 2024**.  
   - Assign a dedicated point of contact in each product team to validate SSO login flows.  

3. **Audit service-account MFA**  
   - Identify any remaining service accounts lacking hardware-key protection.  
   - Generate a one-time token list in Vaultkey and replace password-based access.  

4. **Verification & Reporting**  
   - Run the MFA compliance script (provided in the Vaultkey repo) on **1 February 2024**.  
   - Compile results into the ISO audit readiness checklist and circulate to the audit lead.  

### Risks & Mitigations  

| Risk | Impact | Mitigation |
|------|--------|------------|
| Delayed app installation on personal devices | Non-compliant user accounts | Offer on-site assistance sessions; allow temporary use of backup codes. |
| SSO integration bugs | Disruption of daily workflows | Conduct a staged rollout (pilot group of 5 users) before full deployment. |
| Forgotten service accounts | Security gap | Perform a cross-reference between Peoplebase and Vaultkey inventories. |

### Owner & Contacts  

- **Mira Okafor** – Overall responsibility, escalation point.  
- **Security Lead** – MFA rollout coordination.  
- **Tool-Specific Leads** – SSO integration for each internal system.  

---  

*All teams must confirm completion of their respective tasks by the end of January. The audit team will review the final compliance report on 5 February.*
