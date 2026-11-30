**Wartio GmbH – Internal Security Notice**  
**Title:** Phishing – Fake Invoice from a Hosting Provider  
**Date:** 2024-09-23  
**Author:** Henni Gumprich – Site Reliability Engineer  
**Category:** Phishing / Email Security  

---  

### Situation  
A phishing email was received by several employees that pretended to be an invoice from a hosting provider. The message contained a short text urging the recipient to “pay the overdue invoice” via a hyperlink.  

### Key Indicators  

| Indicator | What to Look For |
|-----------|------------------|
| **Sender address** | Verify the domain of the sender. Legitimate hosting providers will use their own corporate domain (e.g., `@myhost.example`). Spoofed emails often come from free-mail services or domains that differ by a few characters (e.g., `myh0st.example`). |
| **Link destination** | Hover over the link (do **not** click). The URL will usually point to an unrelated domain, a URL-shortener, or a site with a suspicious TLD. |
| **Urgency language** | Phrases like “overdue”, “immediate payment required”, or threats of service interruption are common in phishing. |
| **Attachments** | No legitimate invoice should arrive as an unexpected attachment. If present, treat as suspicious. |

### Recommended Action  

1. **Do not click** the link or open any attachment.  
2. **Check the sender’s domain** against known hosting provider contacts in the *Handbook*.  
3. If the email is suspicious, **forward it to `security@wartio.example`** (or the address configured in *Vaultkey*) for analysis.  
4. Delete the original message after forwarding.  
5. If you have already clicked the link, run a quick malware scan using the endpoint agent managed via *DeviceHub* and report any anomalies.  

### Reporting Process  

- Open a ticket in *Dealbook CRM* → Security → Phishing.  
- Attach the original email (as .eml) and any screenshots.  
- Security will acknowledge within 1 hour and provide further instructions.  

---  

**Reminder:** Always verify unexpected invoices through a separate communication channel (e.g., phone call to the known contact). When in doubt, report – it’s better to be safe than sorry.
