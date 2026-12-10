# Executive Brief (1 Page)

**What happened:** On August 31, 2022, threat actor "Bjorka" advertised 1,304,401,300 SIM card registration records (87 GB uncompressed) for US$50,000; on September 1, 2022, an alleged 2-million-row sample was released containing NIK, MSISDN, telecom operator, and registration date in plaintext.

**Key conclusions:** (1) The dataset is partially authentic (random checks confirmed active numbers; Kominfo stated 15–20% of the sample was valid). (2) Multi-operator records in one table indicate a central aggregation point. (3) The exact breach point is NOT proven without verified network egress logs.

**Indicated ISO/IEC 27001:2022 control gaps:** `A.8.24` (Cryptography), `A.8.11` (Data Masking), `A.8.16` (Monitoring Activities), `A.8.12` (Data Leakage Prevention).

**Executive decisions requested:**
1. Phase out plaintext `NIK#KK#` registration via SMS 4444; transition to authenticated mobile apps with end-to-end encryption and biometric verification.
2. Impose a moratorium and review all third-party, aggregator, and unofficial retail data-sharing agreements (PKS).
3. Establish a Privacy Crisis Response Center and end public inter-agency finger-pointing.
4. Medium-term architecture: migrate toward Decentralized Identity / Zero-Knowledge Proof verification.
