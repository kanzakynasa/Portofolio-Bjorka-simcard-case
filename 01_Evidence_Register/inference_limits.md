# Batas Inferensi Forensik (ISO/IEC 27037, disiplin inferensi)

**Dapat disimpulkan** dari EV-02 (sampel klaim 2 juta baris):
1. Skema seragam: `nik`, `msisdn`, `operator`, `registration_date`.
2. NIK berstruktur 16 digit konsisten dengan format Permendagri 109/2019.
3. Prefiks NDC konsisten dengan operator (mis. 0812 Telkomsel, 0857 Indosat, 0818 XL, 0888 Smartfren).
4. Data multi-operator dalam satu tabel *mengindikasikan* titik agregasi pusat/gateway atau pihak ketiga dengan hak integrasi multi-operator (inferensi logis, bukan bukti langsung).
5. Pakar yang menguji sampel acak melaporkan nomor aktif; ini mendukung bahwa data **sebagian** nyata.

**TIDAK dapat disimpulkan:**
- Bahwa seluruh sampel valid: pejabat Kominfo menyebut 15-20% sampel valid; bagian lain mungkin duplikat/kedaluwarsa (sampel dilaporkan berisi data 2017-2020; satu NIK dapat memuat banyak nomor).
- Bahwa server Kominfo atau Dukcapil diretas langsung (tanpa log egress/netflow).
- Bahwa dataset penuh 1,3 miliar baris asli.
- Identitas pelaku (atribusi rendah; risiko false-flag).

**Ukuran data (baku untuk seluruh paket):** Klaim Bjorka: 1.304.401.300 baris, 87 GB tidak terkompresi (CSV), ~18 GB terkompresi (tangkapan unggahan, dilaporkan CNN Indonesia 1 Sep 2022). Sampel gratis diklaim 2.000.000 baris; ukuran berkas dilaporkan 143,2 MB (detikInet); hitungan independen 1.597.830 baris (JawaPos/pakar) dan 1.048.575 baris terolah (Vaksincom, batas baris Excel).

Gunakan frasa "konsisten dengan" / "mengindikasikan", hindari "membuktikan" untuk atribusi dan keaslian penuh.
