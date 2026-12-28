---
name: satu-take
description: Bikin video motion pendek satu adegan berkesinambungan tanpa cut kasar — satu elemen jangkar bertahan dan berubah antar bagian. Untuk promo produk, teaser, demo fitur, dan klip TikTok vertikal pengguna. Karya orisinal asisten untuk pengguna, boleh dipakai komersial oleh pengguna.
---

# Satu-Take

Skill buatan asisten untuk pengguna. Idenya sederhana dan umum: penonton mengikuti
**satu elemen jangkar** (bentuk, maskot, logo, kartu, kata) yang tidak pernah
hilang dari layar. Antar bagian, elemen itu bergerak, berubah bentuk/warna/
ukuran, dan berubah makna — bukan diganti adegan baru dengan potongan kasar.
Karena mata penonton tidak perlu mencari ulang, video terasa satu tarikan
napas dan enak ditonton sampai habis.

## Lisensi dan asal-usul

- Skill ini ditulis orisinal oleh asisten untuk pengguna (clean-room): teks, alur,
  template, dan script-nya buatan sendiri. **pengguna boleh memakainya untuk
  keperluan komersial** — promo produk, e-book, situs, konten TikTok yang
  mencari income, maupun jasa ke orang lain. Video hasil render adalah
  milik pengguna.
- Skill ini bukan Onetake dan tidak berafiliasi dengannya. Jangan menyalin
  teks, template, contoh, atau kode dari skill motion pihak ketiga yang
  lisensinya nonkomersial; yang boleh dipelajari hanya teknik umum
  (kontinuitas visual, elemen bertahan antar bagian).
- Komponen pihak ketiga tetap pada lisensinya masing-masing:
  HyperFrames Apache-2.0 bila dipakai sebagai renderer; FFmpeg mengikuti
  lisensi build-nya; edge-tts untuk narasi. Itu lisensi alat, bukan
  lisensi atas video hasil karya pengguna.
- Aset di dalam video tanggung jawab pemakai: font hanya yang bebas
  komersial (OFL/MIT/Apache) atau font sistem, musik dan footage harus
  milik pengguna atau berlisensi komersial, logo/screenshot produk sendiri.
  Jangan meniru film orang lain adegan demi adegan.

## Kapan dipakai, kapan tidak

Pakai untuk: teaser/launch produk 10–30 detik, demo fitur bernarasi sampai
±60 detik, promo e-book/situs, pengumuman, klip bahasa dengan satu kata
jangkar yang berubah-ubah.

Tidak cocok untuk: video panjang bercerita banyak tokoh, liputan acara,
tutorial langkah panjang yang butuh banyak layar berbeda, atau konten yang
memang butuh potongan cepat (montase). Untuk itu pakai skill video lain.

## Format bawaan pengguna

- Vertikal **1080×1920** untuk TikTok, 30 fps. Landscape 1920×1080 hanya
  bila pengguna minta.
- Teks penting di zona aman tengah: hindari 12% teratas dan 18% terbawah
  (tertutup UI TikTok), margin kiri-kanan minimal 6% lebar.
- Narasi Indonesia/Vietnam pakai edge-tts yang sudah jalan di sini.
  Suara narasi dominan, musik latar kecil dan rendah sepanjang video.
- Render berat antre satu-satu; VM RAM ketat. Uji dulu resolusi kecil,
  render penuh setelah komposisi disetujui.

## Alur kerja

1. **Brief satu kalimat.** Tulis dulu: video ini membuat penonton paham/
   merasa apa, dan tindakan apa di akhir (komentar kata kunci, klik, beli,
   simpan). Kalau tidak bisa satu kalimat, konsepnya belum jadi.
2. **Pilih elemen jangkar.** Satu benda yang bisa berubah makna: lingkaran
   jadi tombol jadi lencana, kartu kata jadi kartu harga, maskot memegang
   benda yang berganti. Jangkar harus terbaca di ukuran HP dan tetap
   dikenali sesudah berubah (bentuk dasar atau warna khas bertahan).
3. **Peta adegan.** Bagi durasi jadi 3–6 bagian. Tiap bagian tulis:
   waktu mulai–selesai, keadaan jangkar (posisi, ukuran, bentuk, warna),
   teks layar (maksimal ±7 kata), dan kalimat narasi bila ada.
   Aturan sambungan: keadaan akhir bagian N adalah keadaan awal bagian
   N+1; yang berubah hanya sebagian sifat jangkar, sisanya bertahan.
   Beri jeda diam singkat (±0,3 detik) sesudah teks penting muncul
   supaya sempat dibaca.
4. **Komposisi HTML deterministik.** Satu file HTML; semua yang terlihat
   adalah fungsi murni dari waktu `t` (detik). Tidak ada `Date.now()`,
   `Math.random()` tanpa seed, timer, atau fetch jaringan. Sediakan
   `window.satuTakeSeek(t)` dan dukung parameter `?t=` supaya frame mana
   pun bisa dirender persis sama berulang kali. Mulai dari
   `templates/komposisi-vertikal.html` di folder skill ini.
   Bila proyeknya besar dan butuh editor visual, komposisi yang sama bisa
   dipindah ke HyperFrames (Apache-2.0, skill hyperframes_animation):
   ikuti kontrak timeline-nya di sana.
5. **Gerak.** Interpolasi antar keadaan kunci dengan easing halus
   (smoothstep atau ease-out). Gerakan besar pelan dan terbaca, gerakan
   kecil cepat. Kamera semu (zoom/geser seluruh panggung) boleh, asal
   jangkar tidak keluar zona aman. Jangan menganimasikan `left/top/
   width/height` bila bisa `transform` dan `opacity`.
6. **Suara.** Narasi edge-tts direkam dulu, durasi tiap kalimat menentukan
   batas bagian — gambar mengikuti suara, bukan sebaliknya. Efek suara
   kecil pada momen jangkar berubah bentuk boleh, asal asetnya bebas
   lisensi. Musik latar rendah, jangan menutupi narasi.
7. **Render.** Uji: `scripts/render.py` merender frame demi frame dengan
   Chromium headless lalu menggabungkannya dengan FFmpeg. Di VM pengguna,
   `python3` sistem sedang rusak — jalankan script dengan
   `~/workspace/whisper-venv/bin/python` (hanya pustaka standar). Contoh uji kecil:
   540×960, 12 fps. Render serah: 1080×1920, 30 fps, H.264 + AAC,
   `yuv420p`, faststart.
8. **Verifikasi sebelum serah.** Jalankan `scripts/cek-video.py`:
   dimensi, durasi, codec dari ffprobe, plus ekstrak frame di 25/50/75%
   durasi. Periksa mata sendiri: jangkar terlihat di semua frame contoh,
   tidak ada frame kosong/lompat, teks terbaca dan tidak tertutup zona
   UI, sambungan antar bagian terasa berubah bukan berganti.
9. **Serah file.** Laporkan durasi, dimensi, codec, ukuran file yang
   terverifikasi. Posting hanya atas perintah pengguna.

## Aturan kualitas

- Satu jangkar, satu pesan. Kalau ada dua benda berebut perhatian,
  salah satunya turun jadi latar.
- Teks layar bukan transkrip narasi; teks adalah kata kunci yang
  memperkuat, narasi yang menjelaskan.
- Kontras teks terhadap latar minimal terbaca jelas di HP di bawah
  matahari: teks terang di latar gelap atau sebaliknya, jangan abu di abu.
- Perubahan jangkar harus punya alasan makna (kecil→besar = bertumbuh,
  lingkaran→tombol = ajakan bertindak), bukan berubah demi berubah.
- Akhir video kembali menyentuh awal (jangkar kembali ke bentuk/posisi
  semula dengan makna baru) supaya loop TikTok terasa mulus.
- Jangan klaim selesai sebelum file hasil render diverifikasi ffprobe
  dan frame contohnya dilihat.

## Isi folder skill ini

- `templates/komposisi-vertikal.html` — komposisi contoh orisinal:
  jangkar lingkaran berubah jadi kartu lalu lencana dalam 3 bagian, 6 detik.
- `scripts/render.py` — render HTML `?t=` jadi MP4 (Chromium headless +
  FFmpeg, hanya pustaka standar Python).
- `scripts/cek-video.py` — verifikasi ffprobe + ekstrak frame contoh.
- `examples/` — hasil uji render template.
