# Paket GRC v1.1 — Kebocoran Data Registrasi Kartu SIM Nasional 2022 (Bjorka)

Pendamping makalah JITUS: *Rekonstruksi Insiden, Analisis Bukti Digital, dan Penilaian Kepatuhan Hukum-GRC
pada Kasus Kebocoran Data Registrasi Kartu SIM Nasional 2022* (Z. N. Saleh, R. O. Salomon — UPJ, MK INF517).

**v1.1:** angka ukuran data diseragamkan, rujukan pasal dikoreksi berdasarkan sumber resmi/sekunder tepercaya,
klaim validitas data diperhalus, T0 CAPA didefinisikan. Rincian: `CHANGELOG.md`, `09_Meta/CATATAN_VERIFIKASI.md`, `09_Meta/SUMBER_VERIFIKASI.md`.

## Struktur folder
| Folder | Isi | Bagian makalah |
|---|---|---|
| 01_Evidence_Register | Register bukti, batas inferensi, template chain of custody | 3.1 (A) |
| 02_Incident_Reconstruction | Kronologi, inventaris aset | 3.1 (A) |
| 03_Stakeholder_Impact | Dampak aktual vs potensial, RACI | 3.2 (B) |
| 04_Legal_Regulatory | Inventaris norma, IRAC, pemetaan INF517, komparasi GDPR | 3.3 (C) |
| 05_Compliance_Controls | Penilaian ISO/IEC 27001:2022, pemetaan NIST CSF 2.0 | 3.4 (D) |
| 06_Risk_Register | Risk register (skor dihitung L x I) | 3.4 (D) |
| 07_CAPA | Roadmap tindakan korektif & preventif | 3.5 (E) |
| 08_Executive_Advisory | Ringkasan eksekutif, kebijakan responsible disclosure | 3.5 (E) |
| 09_Meta | Metodologi, catatan & sumber verifikasi, lisensi, sitasi | — |
| 10_Paper_and_Presentation | Makalah lengkap JITUS (PDF), slide presentasi (PDF), tautan video YouTube | Seluruh makalah |

CSV dapat dibuka di Excel/Google Sheets (UTF-8). Integritas: `sha256sum -c SHA256SUMS.txt`.

## PERINGATAN PENANGANAN DATA
Repositori ini **tidak boleh** memuat sampel 2.000.000 rekaman (EV-02) atau data pribadi apa pun (NIK, MSISDN, KK).
Lihat `09_Meta/DATA_HANDLING_NOTICE.md`.

## Item yang MASIH terbuka sebelum publikasi final
Lihat bagian "Terbuka" di `09_Meta/CATATAN_VERIFIKASI.md` (EV-05..08, hash bukti, Pasal 95A Adminduk, Pasal 15 UU ITE pasca-2024, rujukan [4][5]).
