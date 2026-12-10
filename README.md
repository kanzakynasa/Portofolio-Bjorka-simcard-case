# GRC Package v1.1 — 2022 Indonesian National SIM Card Registration Data Breach ("Bjorka")

Companion GRC portfolio to the JITUS academic paper: *Incident Reconstruction, Digital Evidence Assessment, and Legal-GRC Compliance Evaluation on the 2022 Indonesian National SIM Card Registration Data Breach* (Z. N. Saleh, R. O. Salomon — Universitas Pembangunan Jaya, Course INF517).

**v1.1 Updates:** standardized breach size figures, corrected statutory citations against authoritative/reputable sources, refined data-validity claims, and defined CAPA T0. See details in `CHANGELOG.md`, `09_Meta/CATATAN_VERIFIKASI.md`, and `09_Meta/SUMBER_VERIFIKASI.md`.

## Folder Structure
| Folder | Contents | Paper Section |
|---|---|---|
| `01_Evidence_Register` | Evidence register, forensic inference limits, chain-of-custody template | 3.1 (A) |
| `02_Incident_Reconstruction` | Incident timeline, affected asset inventory | 3.1 (A) |
| `03_Stakeholder_Impact` | Actual vs. potential impact analysis, RACI governance matrix | 3.2 (B) |
| `04_Legal_Regulatory` | Legal norm inventory, IRAC analysis, INF517 mapping, GDPR/UU PDP comparison | 3.3 (C) |
| `05_Compliance_Controls` | ISO/IEC 27001:2022 control assessment, NIST CSF 2.0 mapping | 3.4 (D) |
| `06_Risk_Register` | Qualitative risk register (Score = L x I) & scoring methodology | 3.4 (D) |
| `07_CAPA` | Prioritized Corrective and Preventive Action (CAPA) roadmap & T0 notes | 3.5 (E) |
| `08_Executive_Advisory` | One-page executive brief, responsible disclosure policy template | 3.5 (E) |
| `09_Meta` | Methodology, verification notes & sources, license, citation, data handling notice | — |
| `10_Paper_and_Presentation` | Full JITUS paper (PDF), presentation slide deck (PDF) | Full Paper |

All CSV files are UTF-8 encoded and can be opened directly in Excel or Google Sheets. Verify integrity with: `sha256sum -c SHA256SUMS.txt`.

## PERINGATAN PENANGANAN DATA
Repositori ini **tidak boleh** memuat sampel 2.000.000 rekaman (EV-02) atau data pribadi apa pun (NIK, MSISDN, KK).
Lihat `09_Meta/DATA_HANDLING_NOTICE.md`.
## DATA HANDLING NOTICE
This repository **must not** contain the 2,000,000-row sample (`EV-02`) or any personal data (NIK, MSISDN, Family Card / KK numbers).
See `09_Meta/DATA_HANDLING_NOTICE.md`.

## Open Items Prior to Final Publication
See the "Open Items" section in `09_Meta/CATATAN_VERIFIKASI.md` (`EV-05..08`, artifact SHA-256 hashes, Population Administration Law Art. 95A, ITE Law Art. 15 post-2024, references [4][5]).
