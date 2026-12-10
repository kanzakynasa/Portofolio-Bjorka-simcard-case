# Alleged Breach of 1.3 Billion SIM Card Registration Records: Digital Forensic Analysis, Cyber Law, and GRC Assessment (GRC Package v1.2)

An independent case-study analysis by the authors (**Zaky Naufal Saleh** & **Rafael Octo Salomon**) developed within an academic learning context (*INF517 Cybersecurity Law & Policy*, Informatics Study Program, Universitas Pembangunan Jaya).

> **Disclaimer & Scope of Analysis**  
> This repository and its accompanying manuscripts constitute an independent case-study analysis by the authors based on Open-Source Intelligence (OSINT) and Governance, Risk, and Compliance (GRC) frameworks using official statements, primary regulations, and sanitized public reports within the authors' analytical scope—**without downloading, storing, or processing raw leaked personal data datasets (Zero-PII)**. This work is **not** an official compliance audit, a law-enforcement investigation, or an official statement of Universitas Pembangunan Jaya or any mentioned institution or operator. Findings regarding *potential control gaps* and recommendations are analytical and do not establish fault, legal liability, or regulatory non-compliance of any specific party without further internal verification. Regulations and standards published after the August 2022 incident—including Indonesia's Personal Data Protection Law (UU No. 27/2022), ISO/IEC 27001:2022, and NIST CSF 2.0—are applied strictly as **retrospective evaluation benchmarks**.

## v1.2 Post-Review Alignment Highlights
- **Title, Narrative & Attribution:** Updated title to emphasize *alleged* scale (uploader's claim); replaced subjective phrasing with objective stakeholder-statement comparisons; clarified independent author attribution.
- **Zero-PII Ethics & Forensic Inference Discipline:** Clarified secondary OSINT provenance (no raw `EV-02` processing); corrected 16-digit NIK format legal basis to **Article 31 of PP No. 40/2019**; distinguished row counts from unique individuals; added multi-source compilation as an alternative hypothesis; added `synthetic_format_check_demo.py` using 100% synthetic records.
- **Legal Precision & Primary Sources:** Strictly separated **In-Force Law (Aug–Sep 2022)** from **Retrospective / Comparative Frameworks**; verified **UU Adminduk Art. 79(3) & Art. 95A**, **PP 71/2019 Art. 14(5) & Art. 24(3)**, and **Permenkominfo 20/2016 Art. 28(c)(4)** with official primary URLs (`peraturan.bpk.go.id`, `jdih.komdigi.go.id`, `iso.org`, `eur-lex.europa.eu`).
- **Potential Control Gaps & Feasibility-Based Controls:** Reframed ISO/IEC 27001:2022 items as *potential control gaps* (retrospective); differentiated observed impacts from conditional downstream risks; grounded SMS channel modernization and SIM-replacement multi-factor authentication (including biometric proportionality & privacy risks) in risk and feasibility assessments.

## Folder Structure
| Folder | Contents | Paper Section |
|---|---|---|
| `01_Evidence_Register` | Secondary OSINT evidence register, forensic inference limits, chain of custody (`chain_of_custody.csv`), synthetic format-check demo (`Zero-PII`) | 2 & 3.1 (A) |
| `02_Incident_Reconstruction` | Chronological public timeline, modeled ecosystem asset categories | 3.1 (A) |
| `03_Stakeholder_Impact` | Observed actual impacts vs. conditional downstream risks, normative RACI governance matrix | 3.2 (B) |
| `04_Legal_Regulatory` | In-force vs. retrospective legal norm inventory (with primary URLs), IRAC analysis, INF517 mapping, GDPR/UU PDP comparison | 3.3 (C) |
| `05_Compliance_Controls` | Retrospective ISO/IEC 27001:2022 *potential control gaps*, NIST CSF 2.0 mapping | 3.4 (D) |
| `06_Risk_Register` | Risk-prioritized qualitative risk register (`Score = L x I`) & scoring methodology | 3.4 (D) |
| `07_CAPA` | Feasibility- & proportionality-based CAPA roadmap and `T0` definition notes | 3.5 (E) |
| `08_Executive_Advisory` | One-page risk-prioritized executive brief & responsible disclosure policy template | 3.5 (E) |
| `09_Meta` | Zero-PII data handling notice, methodology, primary source verification table, license, citation | — |
| `10_Paper_and_Presentation` | Revised full JITUS manuscript (PDF) and revised presentation slide deck (PDF) | Full Study |

All CSV files are UTF-8 (with BOM) for direct use in Excel or Google Sheets. Verify package integrity via: `sha256sum -c SHA256SUMS.txt`.
