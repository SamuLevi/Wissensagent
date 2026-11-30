# Using AI Tools at Wartio  
**Version:** Draft – 2026-08-24  
**Author:** Elif Yıldız, Head of Security  

---

## 1. Scope and Purpose  

This page defines the **permitted use of Artificial-Intelligence (AI) tools** for all Wartio employees, contractors, and university-partner participants. It aligns with:

* German labour law (ArbZG, BUrlG, EntgFG) – ensuring reasonable working hours and fair remuneration when AI assists in tasks.  
* Data-protection legislation (GDPR/DSGVO, BDSG, TDDDG) – safeguarding personal and customer data.  
* Our ISO 27001 certification – maintaining the confidentiality, integrity and availability of information assets.  

The goal is to enable productive AI-assisted work **while protecting confidential information, intellectual property, and compliance obligations**.

---

## 2. Approved AI-Tool Landscape  

| Category | Approved Tool(s) | Primary Use | Remarks |
|----------|------------------|-------------|---------|
| **Code generation & review** | *Gitea Copilot* (enterprise licence) integrated in **Gitea** | Suggesting code snippets, refactoring hints, unit-test templates | Must be reviewed by a human before commit. |
| **Natural-language drafting** | *ChatGPT Enterprise* (restricted to Wartio domain) | Drafting customer emails, internal announcements, knowledge-base articles | Must be labelled (see § 4). |
| **Data analysis & visualization** | *DataWhisper* (private deployment) | Summarising sales data from **Dealbook CRM**, generating dashboards | No export of raw data to external services. |
| **Translation & localisation** | *DeepL Business* (company licence) | Translating UI strings, support articles | Only non-confidential text. |
| **Project-management assistance** | *Parley-Assist* (built-in) | Task-suggestion, meeting-note summarisation | Operates within the **Parley** environment; data stays on-premises. |

> **All other AI services (including free or public cloud APIs) are **prohibited** for any Wartio-related work unless explicitly authorised by the Security Office.**  

---

## 3. General Rules  

1. **No customer data, personal data, or internal secrets** may be uploaded, pasted, or otherwise transmitted to **public** AI services (e.g., free ChatGPT, Bard, Claude).  
2. **All AI-generated output that will be sent to customers, partners, or published externally must be clearly labelled** (see § 4).  
3. **Human review is mandatory** for any AI-suggested code, configuration, or policy document before it is merged, deployed, or signed off.  
4. **Use of AI tools must be logged** in the relevant system (e.g., a comment in the **Gitea** pull-request, a note in **Dealbook CRM**, or a tag in **Peoplebase**).  
5. **Working-time regulations** (ArbZG) apply: time spent interacting with AI counts as work time and must be recorded in the **Peoplebase** timesheet.  
6. **Compensation** for AI-related tasks follows the same remuneration rules as ordinary work (EntgFG). Overtime caused by AI-tool failures must be reported and compensated.  

---

## 4. Labelling AI-Generated Content  

When an AI system creates text that will be communicated outside Wartio (e.g., a customer email, a marketing blog post, a support article), the final document **must contain a visible label** in the first paragraph, e.g.:

```
*This draft was generated with the assistance of ChatGPT Enterprise. Human review and approval have been applied before sending.*
```

The label serves two purposes:

* **Transparency** – informs the recipient that AI contributed to the content.  
* **Accountability** – provides an audit trail for the Security Office to verify compliance.  

For internal documents (e.g., meeting notes) a lighter label such as “*AI-assisted summary*” is sufficient.

---

## 5. Handling Sensitive Data  

### 5.1 What is considered “sensitive”  

* **Customer-identifiable information** (names, email addresses, contract numbers).  
* **Personal data** of employees, partners, or third parties (any data covered by GDPR/DSGVO).  
* **Proprietary code, architecture diagrams, security keys, passwords** (including those stored in **Vaultkey**).  
* **Business-critical metrics** not publicly disclosed (e.g., churn rate, pricing models).  

### 5.2 Prohibited actions  

* Copy-pasting any of the above into a public AI chat window.  
* Uploading files containing sensitive data to an external AI service, even if the file is “encrypted”.  
* Using AI to reverse-engineer or infer confidential information from publicly available sources (e.g., scraping competitor data).  

### 5.3 Approved workflow for limited AI assistance  

1. **Sanitise** the data – remove all identifiers and replace them with placeholders.  
2. **Upload** the sanitized data only to an **in-house** AI platform (e.g., DataWhisper).  
3. **Document** the operation in the relevant ticket (Gitea/Dealbook).  
4. **Obtain** a brief sign-off from the Data-Protection Officer (DPO) for one-off cases that involve borderline data.  

---

## 6. University Project – “AI-Assisted Customer Insights”  

Wartio will collaborate with selected university groups (starting September 2026) on a pilot project that uses AI to analyse **aggregated, anonymised** customer interaction logs.  

### 6.1 Data Access  

* Participants receive **read-only copies** of a **synthetic dataset** generated from real logs.  
* No real personal identifiers are included; all GDPR-relevant fields are pseudonymised.  

### 6.2 Human Oversight  

* Every AI-generated insight must be **approved by a senior Wartio employee** before it can be presented to the university team.  
* The approval is recorded in **Peoplebase** (field: “AI Insight Review”).  

### 6.3 Legal Safeguards  

* Participants sign a **non-disclosure agreement** that mirrors our internal confidentiality clauses.  
* The project is covered by a **Data-Processing Agreement** that limits the use of data to the defined research scope.  

---

## 7. Incident Reporting  

If you suspect that **any** confidential data has been inadvertently sent to a public AI service:

1. **Immediately** notify the Security Office via the dedicated **Parley** channel `#security-ai-incidents`.  
2. Record the incident in the **DeviceHub** incident log, referencing the AI tool, data type, and timestamps.  
3. Follow the standard **Data-Breach** procedure (notify DPO, assess GDPR impact, inform affected parties if required).  

All incidents are subject to internal audit and may be reported to the supervisory authority under the GDPR if a breach is confirmed.

---

## 8. Training & Support  

* **Quarterly AI-Compliance Workshop** – mandatory for all staff.  
* **Self-service guide** in the **Handbook wiki** (section *AI-Tools & Policies*).  
* **Help-desk** reachable via `#it-support-ai` on **Parley** for technical questions.  

---

## 9. Review Cycle  

This page is reviewed **annually** or whenever a new AI service is adopted. The next scheduled review is **2027-08-01**. Updates are approved by the **Security Steering Committee** and communicated through the **Peoplebase** announcement channel.

---

*By using AI tools responsibly, we keep Wartio innovative, secure, and compliant.*
