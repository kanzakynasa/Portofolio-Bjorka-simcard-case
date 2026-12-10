# Risk-Prioritized Executive Brief (1 Page)

> **Disclaimer:** Independent OSINT & GRC case-study analysis by the authors (Zero-PII). Not an official audit, law-enforcement investigation, or official statement of Universitas Pembangunan Jaya or any mentioned entity. Does not establish fault or non-compliance of any party. Post-incident standards/laws (UU PDP 27/2022, ISO/IEC 27001:2022, NIST CSF 2.0) are applied retrospectively.

**Context:** On August 31, 2022, the "Bjorka" account on BreachForums claimed to offer 1.3 billion Indonesian SIM registration rows (claimed 87 GB uncompressed), releasing a sample on September 1, 2022. Stakeholders issued divergent public statements regarding data origin and schema alignment.

**Analytical Boundaries:** (1) Public reports indicate partial sample relevance (~15–20% per Kominfo media statements), while 16-digit NIK syntax conformity (PP 40/2019 Art. 31) and public NDC prefix alignment do **not** prove full identity validity or breach origin, and row counts do not equal unique individuals. (2) Cross-operator schema supports an aggregation or multi-source compilation hypothesis, but no server or institution is established as the breach point without internal logs.

**Retrospective Potential Control Gaps (ISO/IEC 27001:2022):** `A.8.24` (cryptographic protection across storage, transit, and exports), `A.8.11` (role-based data masking / minimization), `A.8.16` (cross-entity anomaly & bulk-access monitoring), and `A.8.12` (data leakage prevention across export channels).

**Risk-Prioritized Strategic Recommendations:**
1. **Third-Party & API Governance (Immediate Priority):** Enforce mTLS, strict query rate-limiting, data-retention minimization on intermediary systems, and security compliance reviews across partner/aggregator agreements (PKS).
2. **Cross-Entity Auditability & Coordinated Crisis Protocol:** Standardize tamper-evident log correlation across validation endpoints and establish a unified RACI crisis-communication and 3x24h notification readiness playbook (aligned with UU PDP Art. 46).
3. **Proportionate Multi-Factor Verification for SIM Replacement:** Strengthen high-risk SIM replacement workflows using risk-based multi-factor verification—evaluating necessity, proportionality, non-biometric alternatives, privacy risks, and strict protection of specific biometric data rather than mandating facial biometrics by default.
4. **Feasibility Study for Registration Channel Modernization:** Conduct an architectural, security, accessibility (including feature-phone users and underserved regions), and operational feasibility assessment before migrating away from SMS 4444 or piloting privacy-preserving verification architectures.
