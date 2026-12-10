# Legal & Regulatory Analysis — IRAC Method (v1.2)

> **Temporal Legal Principle (*Tempus Delicti*):** Legal evaluation strictly separates **(A) Positive Law in Force During the Incident (August–September 2022)** from **(B) Retrospective & Comparative Benchmarks** enacted afterward.

---

## Part A — Positive Law in Force During the Incident (August–September 2022)

### Issue 1 — Potential Criminal Liability for Unauthorized Access & Disclosure
- **Issue:** Under the statutory framework in force in August–September 2022, how are unauthorized access and public offering of SIM registration data evaluated?
- **Rule:**
  - **UU ITE (Law No. 11/2008 jo. Law No. 19/2016)** — **Article 30(1)–(3) jo. Article 46** (unauthorized access / bypassing security systems) and **Article 32(1)–(2) jo. Article 48** (unauthorized transfer or disclosure of confidential electronic information). *(Note: both offenses are retained under the Second Amendment, Law No. 1/2024).*  
    Primary texts: https://peraturan.bpk.go.id/Details/38202/uu-no-11-tahun-2008 ; https://peraturan.bpk.go.id/Details/26071/uu-no-19-tahun-2016
  - **Population Administration Law (Law No. 23/2006 jo. Law No. 24/2013)** — **Article 79(3)** (prohibiting officers and authorized users from disseminating Population Data beyond their authority) and **Article 95A** (*"Any person who without right disseminates Population Data as referred to in Article 79(3) and Personal Data as referred to in Article 86(1a) shall be subject to imprisonment of up to 2 years and/or a maximum fine of IDR 25,000,000"*).  
    Primary text: https://peraturan.bpk.go.id/Details/38743/uu-no-24-tahun-2013
- **Application:** Publicly offering registration records (`EV-01`, `EV-02`) involves unauthorized dissemination of identity-linked electronic data. However, establishing the elements of unauthorized system intrusion (Art. 30), confirming protected civil-registry provenance (Art. 95A), and attributing the act to a specific perpetrator require admissible forensic evidence and judicial proof.
- **Conclusion:** The conduct **potentially satisfies criminal offense elements if proven** through due legal process. Cross-border hosting of the forum further implicates international Mutual Legal Assistance (MLA) mechanisms.

### Issue 2 — Normative System-Reliability Obligations of Electronic System Operators (PSE)
- **Issue:** What statutory reliability and security obligations apply to Electronic System Operators (PSE) managing registration and validation workflows?
- **Rule:** **UU ITE Article 15(1)–(2)** (normative obligation of every PSE to operate electronic systems reliably, securely, and accountably); **Government Regulation (PP) No. 71/2019** (https://peraturan.bpk.go.id/Details/123186/pp-no-71-tahun-2019); and **BSSN Regulation No. 4/2021** for public-sector SPBE systems (https://peraturan.bpk.go.id/Details/175855/peraturan-bssn-no-4-tahun-2021).
- **Application:** Multi-stakeholder SIM registration workflows require coordinated technical and contractual safeguards across regulators, civil-registry APIs, telecom operators, and third-party partners. Because OSINT cannot determine where or how the sample originated, external analysis cannot establish that any specific PSE breached Article 15.
- **Conclusion:** Article 15 establishes the **normative standard of care** for all participating PSEs, without assigning legal fault or non-compliance to any specific institution absent an internal forensic audit.

### Issue 3 — Personal Data Protection Failure Notification Obligations in September 2022
- **Issue:** What breach notification rules governed PSEs in August–September 2022, and can non-compliance be inferred from public sources?
- **Rule:**
  - **PP No. 71/2019 Article 14(5):** requires a PSE to notify affected personal data owners in writing upon a failure to protect personal data.
  - **PP No. 71/2019 Article 24(3):** requires information containment and reporting to law enforcement or relevant ministries/agencies upon serious system disruptions.
  - **Permenkominfo No. 20/2016 Article 28(c)(4):** specifies that written notification to personal data owners (including the reason or cause of the protection failure) must be delivered **no later than 14 (fourteen) days** after the failure is discovered (https://peraturan.bpk.go.id/Details/138920/permenkominfo-no-20-tahun-2016).
- **Application:** Publicly observable responses in early September 2022 focused on stakeholder press statements regarding system status, and the authors found no public documentation of written notifications to individual data subjects. However, direct written notices to individuals or confidential regulatory filings are not necessarily published in open media.
- **Conclusion:** While public transparency was limited, **the absence of a publicly observable notice cannot by itself establish that statutory notification obligations were breached** without official verification.

---

## Part B — Retrospective Evaluation & International Comparative Benchmarks

1. **UU PDP No. 27/2022 (Enacted October 17, 2022 — Retrospective Evaluation Only):**  
   Primary text: https://peraturan.bpk.go.id/Details/229277/uu-no-27-tahun-2022  
   Enacted after the August 2022 incident (with a two-year transition period under Article 74), UU PDP is **non-retroactive** and does not constitute a basis for direct violation in this case. Evaluated retrospectively, **Article 46(1)–(3)** raises the governance bar by mandating written notification within **3 x 24 hours** to both affected data subjects and the supervisory authority (plus public notification in specified high-impact cases).
2. **EU GDPR — Regulation (EU) 2016/679 (Comparative Benchmark):**  
   Primary text: https://eur-lex.europa.eu/eli/reg/2016/679/oj  
   Used strictly as an international benchmark. **Article 33(1)** requires controllers within GDPR's territorial/material scope to notify the competent supervisory authority without undue delay and, where feasible, within **72 hours** of becoming aware of a personal data breach—*unless* the breach is unlikely to result in a risk to the rights and freedoms of natural persons—while **Article 34** governs communication to data subjects when the breach is likely to result in a *high risk*, underpinned by the accountability principle in **Article 5(2)**.
