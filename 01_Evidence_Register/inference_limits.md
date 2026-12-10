# Forensic Inference Limits & Secondary OSINT Scope (ISO/IEC 27037)

## 1. Provenance & Scope of Sample Evaluation (Zero-PII)
- Unlawfully circulated personal data is **not** automatically lawful or ethical to download, store, or process. Accordingly, the authors **did not download, retain, or inspect the raw `EV-02` dataset**.
- All observations regarding the claimed sample are derived from **secondary OSINT desk-review** of official stakeholder statements (`EV-03`, `EV-04`) and sanitized investigative reports by reputable Indonesian technology outlets and cybersecurity analysts published in early September 2022 (CNN Indonesia, Bisnis.com, detikInet, JawaPos, Katadata, Vaksincom).
- Syntactic format-checking methods are demonstrated solely on synthetic dummy data (`synthetic_format_check_demo.py`).

## 2. What Can Be Reasonably Inferred from Sanitized Public Reports
1. **Reported Schema:** Public technical reports consistently describe four columns in the circulated CSV sample: `nik`, `msisdn`, `operator`, and `registration_date`.
2. **16-Digit NIK Structural Conformity (Not Identity Proof):** Reported NIK strings conform syntactically to the 16-digit numbering format governed by **Article 31(1)–(3) of Government Regulation (PP) No. 40/2019** (6-digit province/regency/district code, 6-digit `DDMMYY` birth date with `+40` added to the day for females, and 4-digit serial number). *(Note: PP 40/2019 Art. 31 replaces earlier erroneous references to Permendagri 109/2019, which governs civil-registry forms and books.)*
3. **Public NDC Prefix Alignment:** Reported mobile prefixes correspond to public *Network Destination Code* (NDC) operator blocks under Permenkominfo No. 14/2018 (e.g., `0811`/`0812` Telkomsel, `0815`/`0857` Indosat, `0817`/`0818` XL Axiata, `0881`/`0888` Smartfren). Because no full-dataset primary test was executed by the authors, no aggregate percentage (e.g., "100%") is claimed.
4. **Partial Relevance:** Kominfo officials cited in media reports stated that roughly **15–20%** of inspected sample entries matched relevant records (largely 2017–2020 historical entries), and independent analysts confirmed a subset of active phone numbers.
5. **Cross-Operator Schema Hypotheses:** Multi-operator records within a single schema support a **hypothesis of a centralized aggregation/exchange point**, while **multi-source compilation** (combining records harvested from multiple separate sources or third-party channels) also remains a plausible alternative hypothesis.

## 3. What CANNOT Be Concluded
- **Row Count != Unique Individuals:** Neither the claimed 1,304,401,300 rows nor the sample row count (claimed 2,000,000 rows; independently counted at ~1,597,830 rows in media reports) equals unique citizens. Under telecom regulations, one NIK may register multiple prepaid SIM cards across operators, and historical logs may contain duplicate events.
- **Format Conformity != Authentic Civil Identity:** Matching a 16-digit syntactic pattern does **not** prove an entry corresponds to a real, active citizen registered in Dukcapil's SIAK database.
- **NDC Prefix Alignment != Breach Origin:** NDC prefix tables are public knowledge; matching operator labels can be derived algorithmically and do **not** identify where data leaked from.
- **Plaintext Sample != Unencrypted Origin Storage:** A readable CSV sample does **not** prove that the origin database lacked encryption at rest or establish how data was extracted (plaintext exports can originate from application-layer queries, reports, or post-extraction reformatting).
- **87 GB & 1.3B Figures Are Unverified Claims:** Both the 1.3-billion row count and the 87 GB uncompressed (~18 GB compressed) size must be attributed strictly as **claims by the party offering the data**.
- **No Attribution of Breached Server or Perpetrator:** Without internal system logs, API access logs, and network egress (*netflow*) evidence, no specific government agency, operator, or third party can be established as the breach source, and threat-actor attribution remains unverified.
