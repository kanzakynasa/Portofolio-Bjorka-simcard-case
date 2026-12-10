# Batas Inferensi Forensik (ISO/IEC 27037, disiplin inferensi)

**Yang dapat disimpulkan** dari EV-02 (sampel 2 juta baris):
1. Skema seragam: `nik`, `msisdn`, `operator`, `registration_date`.
2. NIK berstruktur 16 digit valid menurut Permendagri 109/2019 (kode wilayah, tanggal lahir, nomor urut).
3. Prefiks NDC konsisten dengan operator (mis. 0812 Telkomsel, 0857 Indosat, 0818 XL, 0888 Smartfren).
4. Data multi-operator dalam satu tabel => asal dari titik agregasi pusat/gateway atau pihak ketiga ber-hak integrasi multi-operator (inferensi logis, bukan bukti langsung).

**Yang TIDAK dapat disimpulkan:**
- Bahwa server Kemenkominfo atau Dukcapil diretas langsung (tidak ada bukti netflow egress / log transmisi).
- Bahwa dataset penuh 1,3 miliar baris asli (sampel hanya ~0,15%).
- Identitas pelaku (EV-01: atribusi rendah; risiko false-flag).
- Bahwa kunci/kredensial tertentu dipakai, tanpa log API.

Gunakan kalimat berbasis kualifikasi ("konsisten dengan", "mengindikasikan") — hindari "membuktikan" untuk atribusi.
