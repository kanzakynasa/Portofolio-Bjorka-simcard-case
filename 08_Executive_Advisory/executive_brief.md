# Ringkasan Eksekutif (1 halaman)

**Apa yang terjadi:** 31 Agu 2022 Bjorka menawarkan 1,3 miliar data registrasi SIM; 1 Sep sampel 2 juta baris dirilis. Sampel berisi NIK, MSISDN, operator, dan tanggal registrasi dalam plaintext; NIK valid struktur dan prefiks sesuai operator.

**Kesimpulan kunci:** (1) Data bersifat nyata. (2) Data multi-operator dalam satu tabel menunjuk ke titik agregasi pusat, bukan satu operator. (3) Titik peretasan spesifik BELUM terbukti tanpa log egress.

**Celah kontrol:** A.8.24 (kriptografi), A.8.11 (masking), A.8.16 (monitoring), A.8.12 (DLP).

**Keputusan yang diminta:**
1. Hentikan pengiriman `NIK#KK#` via SMS 4444 plaintext; beralih ke aplikasi terotentikasi + biometrik.
2. Moratorium & tinjau seluruh PKS pihak ketiga/aggregator/gerai non-resmi.
3. Bentuk Pusat Tanggap Krisis Privasi dan hentikan saling bantah publik.
4. Jangka menengah: identitas terdesentralisasi / zero-knowledge proof.
