# Analisis IRAC (v1.1)

## Isu 1 — Pertanggungjawaban pidana pelaku
- **Issue:** Apakah penyebaran data registrasi SIM oleh Bjorka memenuhi delik UU ITE?
- **Rule:** UU ITE Pasal 30 dan 32 (versi UU 19/2016 saat tempus delicti; kedua pasal tetap ada di UU 1/2024); UU 24/2013 Pasal 79 jo 95A.
- **Application:** Unggahan dan sampel plaintext (EV-01, EV-02) menunjukkan pengungkapan data ke publik. Pasal 30 memerlukan bukti jalur akses ilegal yang belum tersedia (lihat batas inferensi).
- **Conclusion:** Pasal 32 dan Adminduk: dugaan kuat (prima facie). Pasal 30: perlu bukti log. Yurisdiksi: server luar negeri -> Budapest Convention/MLA.

## Isu 2 — Kewajiban PSE penyelenggara
- **Issue:** Apakah PSE terkait lalai menjaga keandalan dan keamanan sistem?
- **Rule:** UU ITE Pasal 15(1); PP 71/2019; Peraturan BSSN 4/2021.
- **Application:** Data multi-operator berformat plaintext keluar dari titik agregasi (EV-02); kontrol kriptografi, masking, DLP tidak terindikasi (lihat 05_Compliance_Controls).
- **Conclusion:** Kegagalan keandalan sistem terindikasi; entitas bertanggung jawab belum dapat ditetapkan tanpa audit forensik.

## Isu 3 — Notifikasi insiden
- **Issue:** Apakah ada pemberitahuan kepada subjek data?
- **Rule:** PP 71/2019 Pasal 14(5) (pemberitahuan tertulis); Permenkominfo 20/2016 Pasal 28c (14 hari); PP 71 Pasal 24(3) (pengamanan & pelaporan). Tolok ukur: GDPR Art. 33 (72 jam); UU PDP (3x24 jam, tidak berlaku surut).
- **Application:** Respons publik Sep 2022 berupa bantahan antarlembaga; notifikasi tertulis ke subjek data tidak tercatat dalam bukti.
- **Conclusion:** Dugaan pelanggaran administratif; defisit akuntabilitas dibanding GDPR Art. 5(2).
