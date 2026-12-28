---
name: hapus-watermark-video-sendiri
description: Menghilangkan watermark/logo dari video milik pengguna sendiri atau yang ia punya izin tertulis untuk mengeditnya, memakai FFmpeg delogo dan OpenCV inpaint lokal CPU, dengan gerbang kepemilikan, penandaan kotak, dan QC sebelum/sesudah. Bukan untuk video orang lain, preview stock berbayar, atau menghapus tanda kepemilikan/hak cipta orang lain.
---

# Hapus Watermark Video Sendiri

## Gerbang kepemilikan (wajib, di awal)

Sebelum menyentuh file, pastikan satu hal: video ini milik pengguna sendiri
(mis. watermark aplikasi edit di videonya, logo lama channelnya) atau ia
punya izin tertulis untuk mengeditnya. Bila tidak jelas, tanya dulu.
Video orang lain, preview stock berbayar, dan watermark kepemilikan/hak
cipta orang lain tidak dikerjakan. Skrip mewajibkan flag `--milik-sendiri`
sebagai pernyataan itu.

## Metode, dari yang paling ringan

1. **Crop** bila watermark di tepi dan memotongnya tidak merusak komposisi
   atau subtitle. Paling bersih, tanpa artefak.
2. **FFmpeg delogo** (`scripts/hapus_watermark.py delogo`): interpolasi dari
   cincin piksel di tepi kotak. Tercepat, CPU. Bagus di latar polos/gradasi,
   lemah di tekstur ramai: hasilnya blur memanjang.
3. **FFmpeg removelogo** dengan mask PNG seukuran frame (putih = area logo)
   bila bentuk watermark tidak kotak dan mask bisa dibuat rapat.
4. **OpenCV inpaint Telea/NS** (`scripts/hapus_watermark.py opencv`):
   mengisi area mask dari struktur sekitar per frame, ditambah EMA temporal
   (alpha 0,35) agar tidak flicker. Untuk teks semi-transparan jangan pakai
   kotak penuh: buat mask rapat dulu (`scripts/hapus_watermark.py mask`,
   ambang sekitar 9 untuk teks tipis) lalu `opencv --mask mask.png`.
   Uji 2026-12-26: kombinasi delogo sudut + mask rapat tengah menang di
   kedua area (PSNR 27,6 dan 30,3 dB terhadap frame bersih).
5. **Inpainting AI** hanya bila model terinstall dan lisensinya mengizinkan
   pemakaian pengguna (termasuk komersial bila videonya menghasilkan uang).
   Status evaluasi 2026-12-26 di `references/kandidat-github.md`:
   ProPainter dan E2FGVI non-komersial, tidak dipasang untuk produksi;
   LaMa/IOPaint Apache-2.0 untuk gambar, berat (PyTorch) dan per frame
   tanpa konsistensi temporal, belum dipasang di mesin RAM kecil ini.

## Menandai area watermark

- Ambil frame sampel (awal/tengah/akhir), tandai kotak `x,y,w,h` dalam
  piksel frame asli. Beri margin 2–6 px di luar watermark untuk halo
  kompresi, tapi jangan menelan subtitle/wajah/objek penting.
- Semi-otomatis: potong contoh watermark dari satu frame sebagai template
  PNG, lalu `scripts/hapus_watermark.py deteksi video.mp4 template.png`
  (template matching OpenCV, median lokasi dari 9 frame sampel). Skor
  median di bawah 0,6 atau lokasi berpindah = watermark bergerak/transparan,
  kembali ke penandaan manual per segmen.
- Watermark bergerak: bagi video per segmen posisi, proses tiap segmen
  dengan kotaknya, gabung kembali. Jangan satu kotak raksasa.

## Perlindungan isi

- Kotak tidak boleh menimpa subtitle, wajah, tangan yang sedang beraksi,
  atau teks penting. Bila watermark menimpa area itu, hasil inpaint akan
  mengarang isi: laporkan ke pengguna dan tawarkan crop/blur jujur/cover logo
  baru, jangan klaim bersih.
- Audio tidak diubah (`-c:a copy`). Resolusi dan fps dipertahankan.

## QC wajib sebelum klaim selesai

- Strip frame sebelum/sesudah pada detik yang sama, zoom area watermark.
- Ukur di ROI watermark terhadap frame bersih bila ada: PSNR naik dan sisa
  energi teks turun. Tanpa frame bersih, nilai artefak secara visual:
  bayangan huruf, blur memanjang, flicker antar frame.
- Laporkan waktu proses per detik video dan metode yang dipakai.
- Batas jujur: watermark besar, transparan di tengah wajah, atau bergerak
  cepat tidak hilang bersih dengan metode CPU ini; yang tersisa bayangan
  atau blur. Katakan apa adanya, tawarkan sampel pendek untuk dinilai pengguna
  sebelum render penuh.

## Dependensi terpasang

- FFmpeg 9.1 dengan filter `delogo` dan `removelogo` (terverifikasi).
- OpenCV 5.1.0 + NumPy 2.4.6 di `~/workspace/editing-pro-venv`
  (inpaint Telea/NS dan matchTemplate terverifikasi).
- Jalankan skrip dengan `~/workspace/editing-pro-venv/bin/python`.
- Tanpa kartu, API key, akun, telemetri, dan tanpa GPU untuk uji kecil.
  GPU hanya pekerjaan berat sesuai aturan pengguna dan setelah cek kuota.
