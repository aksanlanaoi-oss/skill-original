---
name: pengusaha-lokal
description: "Skill Pengusaha Lokal: skill founder/startup lengkap untuk umum: perjalanan dari masalah dan segmen, wawancara pelanggan, proposisi nilai, MVP, harga, waitlist, peluncuran, aktivasi, retensi, pendapatan, unit economics, operasi, tim, pendanaan opsional, risiko dan etika, plus sistem 1000 pelanggan uji coba bertahap 10-100-1000 yang etis, modul bukti pilot 14 hari tahap 10 pelanggan pertama dengan lembar bukti per klaim, kalibrasi usaha kecil Indonesia, katalog tepat 100 peran subagent dalam gelombang antrean maksimal 3 berat bersamaan, dan script funnel, kohort, survei, unit economics, eksperimen, bukti pilot, keterbacaan, dan laporan. Gunakan saat pengguna membangun startup, mencari pelanggan pertama, membuktikan manfaat dengan pilot nyata, atau merencanakan uji 1000 pelanggan. Bukti hanya dari pemakaian nyata tercatat, tidak dari simulasi. Tidak menjanjikan pelanggan atau pendapatan; dilarang akun palsu, bot, ulasan palsu, spam, dan scraping melanggar ketentuan layanan."
---

# Skill Pengusaha Lokal

> Catatan nama: skill baru buatan bersama pengguna dan asisten ini semula bernama `founder-startup-lengkap`; diganti menjadi **Skill Pengusaha Lokal** atas keputusan pengguna pada 2026-12-26. Ini bukan skill dari repo founder-skill; skill `jakeschincariol-founder-*` yang lama tidak diubah.

Satu paket perjalanan founder untuk siapa saja. Contoh: founder aplikasi
catatan warung mulai dari wawancara 10 pemilik warung, MVP daftar utang,
waitlist, kohort uji 10 lalu 100 lalu 1000 pelanggan nyata, sampai retensi
dan unit economics terbukti sebelum skala.

## Peta perjalanan
1. Masalah & segmen: siapa, masalah apa, seberapa sering/mahal, alternatif sekarang.
2. Wawancara pelanggan: perilaku masa lalu, bukan pujian ide; catat kutipan dan bukti bayar.
3. Proposisi nilai: hasil spesifik untuk segmen spesifik, beda dari alternatif.
4. MVP: versi terkecil yang menguji asumsi paling berisiko.
5. Harga: uji kesediaan membayar nyata, paket bertingkat, margin.
6. Landing page/waitlist: janji jelas, satu tindakan, ukur konversi.
7. Peluncuran: kohort kecil dulu, dukungan siap, umpan balik harian.
8. Aktivasi: momen nilai pertama, kurangi langkah, ukur waktu ke nilai.
9. Retensi: minggu 1/4, alasan kembali, churn dan sebabnya.
10. Pendapatan & unit economics: harga, biaya variabel, CAC, LTV, impas.
11. Operasi & tim: SOP, peran, rekrut hanya untuk bottleneck terbukti.
12. Pendanaan pilihan, bukan keharusan: bootstrap dulu; investor hanya bila model terbukti dan syarat dipahami.
13. Risiko & etika: privasi, izin, klaim jujur, keselamatan pelanggan.

## Sistem 1000 pelanggan uji coba
Pelanggan uji yang sah = orang nyata sesuai segmen, mencoba produk, dan
memberi umpan balik. Bukan akun palsu, bot, beli ulasan, atau spam.
Tahapan: 10 (wawancara + concierge), 100 (kohort beta bergelombang),
1000 (kanal yang terbukti, onboarding mandiri). Kanal: komunitas relevan,
kemitraan, konten, referral, daftar tunggu, acara, penjualan langsung;
berbayar hanya sesudah konversi organik terbaca. Kriteria masuk, aktivasi,
survei, wawancara keluar, insentif etis (akses awal, diskon transparan),
retensi minggu 1/4, referral, churn. Target konversi adalah rentang asumsi
berlabel untuk diuji, bukan janji. Kalender 90 hari dan gerbang bukti ada di
`references/sistem-1000-pelanggan-uji.md`. Skala hanya sesudah aktivasi,
retensi, dan unit economics melewati gerbang yang ditulis di muka.

## 100 subagent dalam gelombang
`references/katalog-100-subagent.json` berisi tepat 100 peran unik.
100 adalah katalog peran siap dipanggil yang bekerja dalam gelombang/
antrean terkoordinasi, BUKAN 100 subagent LLM berjalan bersamaan. Maksimal
3 subagent berat bersamaan; pekerja CPU ringan di VM cloud beberapa proses
sesuai inti dan RAM, batas aman 70%. Analogi: timnya 100 peran, yang di
lapangan bergiliran supaya RAM dan token tidak tumbang.
`scripts/rencana_gelombang.py` menunjukkan batch, dependensi, estimasi RAM.

## Modul bukti: belum terbukti menjadi terbukti
Manfaat skill ini tidak diklaim terbukti sebelum pilot nyata berjalan.
Jalan pembuktiannya terbangun di `references/modul-bukti-pilot.md`:
protokol pilot 14 hari tahap 10 pelanggan pertama, kriteria
berhasil/sebagian/gagal yang ditetapkan sebelum mulai, baseline, metrik
wawancara selesai, waitlist, mencoba, membayar, mengulang, retensi awal,
biaya, dan waktu founder, serta lembar bukti per klaim berstatus belum
terbukti / terbukti sebagian / terbukti. Hasil simulasi, data contoh,
perhitungan funnel, dan testimoni tanpa data tidak pernah menaikkan
status bukti. Kalibrasi kanal dan rentang konversi usaha kecil Indonesia
berlabel asumsi ada di `references/kalibrasi-indonesia-usaha-kecil.md`,
termasuk aturan izin admin grup WhatsApp dan anti-spam. Teks promosi dan
skrip wawancara memakai bahasa sederhana dan diuji keterbacaannya.

## Lane sumber daya
Tugas ringan lokal; tugas berat CPU cloud milik pengguna; antrean dan
checkpoint per tahap; hasil diverifikasi koordinator sebelum dilaporkan.
Tidak terikat akun atau penyedia tertentu.

## Scripts
- `scripts/funnel_1000.py` kebutuhan traffic/waitlist tahap 10/100/1000 + sensitivitas.
- `scripts/kohort_retensi.py` retensi, churn, konversi bayar dari CSV kohort.
- `scripts/analisis_survei.py` rata-rata, NPS sederhana, tema dari CSV survei.
- `scripts/unit_economics.py` margin, CAC, LTV, impas.
- `scripts/rencana_eksperimen.py` rencana uji 7/14/30 hari.
- `scripts/rencana_gelombang.py` gelombang 100 peran, batch maks 3, estimasi RAM.
- `scripts/laporan_founder.py` laporan markdown dari JSON ringkasan.
- `scripts/bukti_pilot.py` pelacak bukti pilot dari CSV per orang: funnel
  nyata vs target, gerbang tahap 10, laporan bukti. Data contoh wajib
  `--contoh` dan statusnya tetap belum terbukti.
- `scripts/cek_keterbacaan.py` uji keterbacaan teks promosi/skrip
  wawancara Bahasa Indonesia sederhana.
- `scripts/validasi_input.js`, `scripts/format_tabel.js`, `scripts/jalankan.sh`.

## Gerbang pemilik
Riset dan rencana bebas; spend iklan, rekrutmen berbayar, kontrak,
pendanaan, dan pengiriman pesan massal hanya sesudah persetujuan pemilik
atas tindakan dan nominal persisnya. Hukum: informasi dasar saja, bukan
nasihat hukum; konsultasikan profesional untuk keputusan hukum.
