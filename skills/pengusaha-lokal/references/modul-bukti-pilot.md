# Modul Bukti Pilot — dari Belum Terbukti Menjadi Terbukti

Prinsip: bukti nyata hanya datang dari pemakaian founder dan pelanggan
sungguhan yang tercatat. Simulasi, contoh data, perhitungan funnel, dan
testimoni tanpa data TIDAK pernah disebut bukti.

## Protokol pilot 14 hari, tahap 10 pelanggan pertama

Tujuan pilot bukan membuktikan 1000 pelanggan. Tujuan pilot adalah
membuktikan tahap pertama: 10 pelanggan uji nyata mau mencoba, dan cukup
banyak yang membayar serta mengulang, dengan biaya dan waktu founder yang
masuk akal.

### Sebelum mulai (hari 0) — tetapkan di muka
Tulis sebelum pilot berjalan, jangan diubah di tengah jalan untuk
membuat hasil terlihat bagus:
1. Segmen dan masalah yang diuji, satu kalimat.
2. Tawaran dan harga uji persisnya.
3. Kriteria berhasil, sebagian, dan gagal (angka, bukan perasaan).
4. Baseline: keadaan sekarang sebelum pilot (misalnya 0 pelanggan,
   0 order, kanal yang sudah pernah dicoba dan hasilnya).
5. Anggaran maksimum dan waktu founder maksimum selama 14 hari.
6. Kanal rekrutmen yang akan dipakai, dengan izin yang dibutuhkan.
7. Tanggal evaluasi hari ke-7 dan hari ke-14.

### Hari 1–3: wawancara dan rekrut
- Wawancara minimal 10 orang sesuai segmen. Tanya perilaku masa lalu:
  terakhir kali masalah itu muncul, apa yang dilakukan, berapa biaya/
  waktunya, alternatif apa yang dipakai. Jangan tanya "kalau ada aplikasi
  seperti ini mau pakai?" sebagai bukti permintaan.
- Catat: wawancara selesai, kutipan masalah dengan kata mereka sendiri,
  kesediaan mencoba (waitlist/minat tercatat), kanal asal.
- Minta izin sebelum menghubungi lagi. Satu pengingat sopan cukup.

### Hari 4–10: 10 pelanggan mencoba
- Undang dari waitlist/wawancara sampai 10 orang benar-benar mencoba
  (memakai produk/jasa pertama kali, bukan hanya klik atau mendaftar).
- Catat per orang: tanggal mencoba, membayar atau tidak, jumlah order/
  pemakaian, biaya yang keluar, waktu founder per pelanggan, hambatan.
- Umpan balik sesudah mencoba: apa yang membantu, apa yang mengganggu,
  mau memakai lagi atau tidak, alasannya dengan kata mereka.

### Hari 11–14: mengulang, retensi awal, evaluasi
- Tawarkan pemakaian kedua kepada yang sudah mencoba, tanpa paksaan.
- Catat yang mengulang dan yang tidak, beserta alasannya.
- Hari ke-14: hitung funnel nyata vs target dengan
  `scripts/bukti_pilot.py`, nilai gerbang tahap 10, tulis keputusan:
  lanjut ke tahap 100, putar arah (ubah satu hal: segmen, tawaran,
  harga, kanal, atau jam), atau berhenti.

## Metrik wajib
| Metrik | Definisi |
|---|---|
| Wawancara selesai | Orang segmen yang diwawancara sampai selesai, bukan yang hanya disapa |
| Waitlist/minat | Orang yang menyatakan mau mencoba dan memberi izin dihubungi |
| Mencoba | Orang yang benar-benar memakai pertama kali |
| Membayar | Orang yang membayar dengan uang nyata, bukan janji |
| Mengulang | Orang membayar/memakai lagi sesudah pertama kali |
| Retensi awal | Masih memakai pada hari ke-7/14 dari pertama mencoba |
| Biaya | Total biaya pilot dan biaya per pelanggan membayar |
| Waktu founder | Jam founder untuk rekrut, melayani, dan mencatat |

## Kriteria gerbang tahap 10 (default, sesuaikan sebelum mulai)
- **Lolos**: ≥10 wawancara, ≥10 mencoba, ≥5 membayar, ≥2 mengulang,
  biaya per pelanggan membayar tidak melewati margin yang ditetapkan,
  dan tidak ada keluhan keselamatan/privasi yang belum selesai.
- **Sebagian**: funnel bergerak (ada yang mencoba dan membayar) tetapi
  satu angka di bawah target. Putar arah satu hal, ulangi pilot 14 hari.
- **Gagal**: sesudah kanal benar-benar dijalankan, <3 mencoba atau
  0 membayar, atau pelanggan hanya mau bila gratis/ditalangi.
  Berhenti atau ganti segmen/masalah; jangan menambah biaya promosi.

Untuk jasa lokal berbayar di muka, "mencoba" dan "membayar" bisa orang
yang sama pada order pertama; kriteria ditulis menyesuaikan modelnya
sebelum pilot mulai.

## Lembar bukti per klaim
Setiap klaim manfaat dicatat satu baris. Status hanya naik bila data
nyata mendukungnya.

| Klaim | Bukti yang dibutuhkan | Status | Tanggal | Sumber data |
|---|---|---|---|---|
| Founder pemula bisa dapat 10 pelanggan uji pertama dengan sistem ini | Pilot nyata: ≥10 mencoba tercatat per orang | belum terbukti | — | — |
| Pelanggan mau membayar harga uji | Transaksi nyata tercatat, bukan janji | belum terbukti | — | — |
| Pelanggan mengulang | ≥2 pelanggan membayar lagi tercatat | belum terbukti | — | — |
| Kanal rekrutmen bekerja | Jumlah minat/mencoba per kanal tercatat | belum terbukti | — | — |
| Biaya dan waktu founder masuk akal | Catatan biaya + jam founder selama pilot | belum terbukti | — | — |
| Bahasa materi mudah dipahami pemula | Uji keterbacaan + pertanyaan klarifikasi dari peserta nyata | belum terbukti | — | — |

Status yang sah: `belum terbukti`, `terbukti sebagian` (data nyata ada
tetapi target belum penuh atau baru satu pilot), `terbukti` (target
tercapai pada pilot nyata dan datanya bisa diperiksa ulang).

## Aturan anti-klaim-palsu
- Hasil script dari data contoh selalu diberi label CONTOH dan statusnya
  tetap belum terbukti.
- Angka funnel hasil perhitungan adalah kebutuhan/asumsi, bukan hasil.
- Testimoni hanya dipakai bila orangnya nyata, izinnya ada, dan angka
  funnel-nya ikut dilaporkan, termasuk yang gagal.
- Laporkan juga yang tidak berhasil: yang menolak, berhenti, dan alasannya.
- Satu pilot yang lolos membuktikan tahap 10 untuk segmen itu, bukan
  membuktikan 100 atau 1000 pelanggan. Tiap tahap butuh buktinya sendiri.
