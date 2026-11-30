## CRA Reporting Duty – Effective 11 September 2026  

**Author:** Elif Yıldız, Head of Security  
**Date:** 7 September 2026  

---

### What you need to know  

- **Active-exploitation incidents** in the WG-200 firmware must now be reported to the CRA **within 24 hours** of detection.  
- The reporting procedure itself **does not change** for the majority of staff – continue to log incidents in **Vaultkey** and update the corresponding ticket in **Dealbook CRM** as usual.  
- The only new requirement is the **24-hour turnaround** for any WG-200 firmware vulnerability that is confirmed to be actively exploited in the wild.  

### Who is on duty  

| Role | Name | Shift (UTC) |
|------|------|-------------|
| Primary Incident Responder | **Marta Köhler** | 08:00 – 16:00 |
| Secondary Responder | **Jonas Becker** | 16:00 – 00:00 |
| Night Watch | **Lea Schmidt** | 00:00 – 08:00 |
| Backup (on-call) | **Thomas Braun** | As needed |

- The on-duty responder is responsible for **verifying exploitation**, **creating the CRA report**, and **ensuring submission** before the 24-hour deadline.  
- If the primary responder is unavailable, the secondary responder takes over. Night Watch handles any incidents that arise after hours.  

### What you should continue doing  

1. **Detect** – Use **DeviceHub** alerts and **Parley** monitoring to spot potential WG-200 issues.  
2. **Document** – Record findings in **Vaultkey** with full logs and evidence.  
3. **Escalate** – Open a ticket in **Dealbook CRM** and tag it `WG-200-Exploit`.  
4. **Notify** – Inform the on-duty responder via **Peoplebase** chat channel #security-incidents.  

No other processes are altered. If you have questions, reach out to the on-duty responder or consult the **Handbook** entry “Vulnerability Reporting – CRA”.  

---  

*Please treat this as a reminder: the 24-hour CRA reporting window applies only to **actively exploited** WG-200 firmware vulnerabilities.*
