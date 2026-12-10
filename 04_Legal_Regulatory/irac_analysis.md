# IRAC Legal Analysis (v1.1)

## Issue 1 — Criminal Liability of the Threat Actor
- **Issue:** Does Bjorka's dissemination of SIM card registration data satisfy criminal offenses under Indonesia's Electronic Information and Transactions Law (UU ITE)?
- **Rule:** UU ITE Articles 30 and 32 (Law 19/2016 version applicable at *tempus delicti*; both articles remain in Law 1/2024); Population Administration Law (UU 24/2013) Article 79 jo. Article 95A.
- **Application:** The forum listing and plaintext sample (`EV-01`, `EV-02`) demonstrate unauthorized public disclosure of electronic data. Article 30 requires proof of unauthorized system access, which is not yet available in public artifacts (see `01_Evidence_Register/inference_limits.md`).
- **Conclusion:** Article 32 and the Population Administration Law show strong *prima facie* allegations. Article 30 requires corroborating intrusion/access logs. Cross-border server hosting triggers Budapest Convention / Mutual Legal Assistance (MLA) mechanisms.

## Issue 2 — Obligations of Electronic System Operators (PSE)
- **Issue:** Did the relevant Electronic System Operators (PSE) fail to maintain reliable and secure electronic systems?
- **Rule:** UU ITE Article 15(1); Government Regulation (PP) No. 71/2019; BSSN Regulation No. 4/2021.
- **Application:** Plaintext multi-operator records surfaced from an apparent aggregation point (`EV-02`); cryptographic protection, data masking, and DLP controls are not indicated (see `05_Compliance_Controls/`).
- **Conclusion:** System reliability failure is indicated; however, the specific responsible entity cannot be conclusively established without an internal forensic audit.

## Issue 3 — Incident Notification
- **Issue:** Were affected data subjects notified of the personal data protection failure?
- **Rule:** PP 71/2019 Article 14(5) (written notification); Permenkominfo 20/2016 Article 28(c) (14-day deadline); PP 71/2019 Article 24(3) (incident containment & reporting). Benchmarks: EU GDPR Article 33 (72 hours); UU PDP No. 27/2022 (3x24 hours, non-retroactive).
- **Application:** Public responses in September 2022 consisted primarily of inter-agency denials; no written notification to affected data subjects is recorded in public evidence.
- **Conclusion:** Alleged administrative non-compliance and a clear accountability gap compared to EU GDPR Article 5(2).
