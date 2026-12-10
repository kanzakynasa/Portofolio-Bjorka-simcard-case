# Forensic Inference Limits (ISO/IEC 27037, Inference Discipline)

**Can be reasonably inferred** from `EV-02` (alleged 2-million-row sample):
1. Uniform schema: `nik`, `msisdn`, `operator`, `registration_date`.
2. 16-digit NIK structure consistent with Minister of Home Affairs Regulation (Permendagri) No. 109/2019.
3. Mobile network prefixes (NDC) consistent with listed telecom operators (e.g., 0812 Telkomsel, 0857 Indosat, 0818 XL, 0888 Smartfren).
4. Multi-operator records in a single unified table *indicate* a centralized aggregation point/gateway or a third party with multi-operator integration privileges (logical inference, not direct proof).
5. Independent experts testing random entries reported active phone numbers, supporting that the dataset is **partially** authentic.

**CANNOT be concluded:**
- That the entire sample is valid: Kominfo officials stated 15–20% of the sample was valid; other entries may be duplicates or outdated (the sample reportedly contains 2017–2020 records; a single NIK can be linked to multiple phone numbers).
- That Kominfo or Dukcapil servers were directly compromised (no verified egress/netflow logs available).
- That the full alleged 1.3-billion-row dataset is authentic.
- The true identity of the threat actor (low attribution confidence; false-flag risk).

**Standardized dataset size (across this package):** Bjorka's claim: 1,304,401,300 rows, 87 GB uncompressed (CSV), ~18 GB compressed (upload screenshot reported by CNN Indonesia, 1 Sep 2022). Free sample claimed at 2,000,000 rows; file size reported at 143.2 MB (detikInet); independent row counts of 1,597,830 rows (JawaPos/experts) and 1,048,575 processed rows (Vaksincom, Excel row limit).

Use precise phrasing such as "consistent with" or "indicates"; avoid "proves" for threat attribution and full-dataset authenticity.
