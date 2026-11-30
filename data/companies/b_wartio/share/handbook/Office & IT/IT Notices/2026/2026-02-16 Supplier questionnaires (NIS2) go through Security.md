**Document:** Supplier Questionnaires (NIS2) – Process Flow  
**Date:** 2026-02-16  
**Author:** Elif Yıldız, Head of Security  

---  

### Scope  
All incoming supplier security questionnaires that reference the NIS2 directive must be handled centrally by the Security team. This ensures consistent answers, proper risk assessment, and compliance with internal policies.

### Procedure  

1. **Reception**  
   - Suppliers send questionnaires directly to the designated contact address **security@wartio.example**.  
   - The mailbox is monitored by the Security team via the **Vaultkey** mailbox integration.

2. **Initial Triage**  
   - The first responder logs the receipt in **Dealbook CRM** under the “Supplier Questionnaire” activity type, attaching the original file.  
   - If the questionnaire is unrelated to NIS2 (e.g., GDPR only), it is routed to the appropriate department; otherwise, it proceeds to step 3.

3. **Assignment**  
   - The Security lead (currently Elif Yıldız) assigns the questionnaire to a security analyst in **Peoplebase** using the “Assign Task” function.  
   - The analyst receives a notification in **Parley** and a task entry in **DeviceHub** for tracking.

4. **Response Drafting**  
   - The assigned analyst prepares a draft response using the internal **Handbook** templates for NIS2.  
   - All draft content is stored in **Gitea** as a private repository branch titled `questionnaire-<supplier-name>-draft`.

5. **Review & Approval**  
   - The draft is reviewed by the Security lead.  
   - Upon approval, the final version is merged into the `master` branch of the repository and exported as a PDF.

6. **Delivery**  
   - The approved PDF is sent back to the supplier from the **security@** address.  
   - A copy of the final response is archived in **Vaultkey** for audit purposes.

7. **Record Keeping**  
   - The completed questionnaire entry in **Dealbook CRM** is marked “Closed – NIS2”.  
   - All related artifacts (original questionnaire, draft, final PDF) remain linked in the CRM record.

### Responsibilities  

| Role | Responsibility |
|------|----------------|
| **Security Team (security@)** | Central receipt, logging, and dispatching of questionnaires. |
| **Assigned Analyst** | Drafting response using Handbook templates, storing work in Gitea. |
| **Security Lead (Head of Security)** | Review, final approval, and ensuring compliance with NIS2. |
| **Compliance Auditor** | Periodic review of archived responses in Vaultkey. |

### Notes  

- **Do not** answer questionnaires directly from personal mailboxes.  
- Use only the approved templates; custom wording must be approved by the Security Lead.  
- All communications must be traceable in Dealbook CRM for audit readiness.
