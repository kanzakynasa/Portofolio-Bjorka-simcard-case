# Analisis IRAC

## Isu 1 — Pertanggungjawaban pidana pelaku
- **Issue:** Apakah penyebaran data registrasi SIM oleh Bjorka memenuhi delik UU ITE?
- **Rule:** UU ITE Pasal 30 (akses ilegal), Pasal 32 (transfer/pengungkapan data elektronik rahasia); UU 24/2013 Pasal 79 jo 95A.
- **Application:** Unggahan + sampel plaintext (EV-01, EV-02) menunjukkan pengungkapan data ke publik tanpa hak. Akses ilegal (Pasal 30) memerlukan bukti jalur intrusi yang belum tersedia (lihat batas inferensi).
- **Conclusion:** Pasal 32 dan UU Adminduk: dugaan kuat. Pasal 30: perlu bukti log. Yurisdiksi: server luar negeri -> Budapest Convention/MLA.

## Isu 2 — Kewajiban PSE penyelenggara
- **Issue:** Apakah PSE terkait lalai menjaga keandalan dan keamanan sistem?
- **Rule:** UU ITE Pasal 15(1); PP 71/2019; Peraturan BSSN 4/2021.
- **Application:** Data multi-operator berformat plaintext lolos keluar dari titik agregasi (EV-02); tidak ada kontrol kriptografi, masking, DLP (lihat 05_Compliance_Controls).
- **Conclusion:** Kegagalan keandalan sistem terindikasi; entitas spesifik yang bertanggung jawab belum dapat ditetapkan tanpa audit forensik.

## Isu 3 — Notifikasi insiden
- **Issue:** Apakah ada pemberitahuan kepada subjek data?
- **Rule:** PP 71/2019 (kewajiban notifikasi); GDPR Art. 33 (72 jam, sebagai tolok ukur); UU PDP (3x24 jam, tidak berlaku surut).
- **Application:** Respons publik September 2022 berupa bantahan antarlembaga; tidak ada notifikasi ke subjek data tercatat.
- **Conclusion:** Dugaan pelanggaran administratif; defisit akuntabilitas vs GDPR Art. 5(2).
