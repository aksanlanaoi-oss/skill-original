---
name: 1000-gaya-animasi
description: Katalog tepat 1000 gaya animasi video vertikal (25 keluarga x 8 palet x 5 gerakan) dengan script Python dan CLI Rust untuk mencari gaya, memvalidasi katalog, dan merender contoh 720x1280. Gunakan saat pengguna minta clone/tiru gaya animasi dari video referensi, memilih gaya animasi untuk topik tertentu, membuat kinetic typography, explainer, panel teknis, caption karaoke, atau contoh animasi vertikal. Gaya boleh ditiru, merek/maskot/aset orang jangan disalin.
compatibility: Python dengan PIL di ~/workspace/editing-pro-venv/bin/python dan ffmpeg untuk render. CLI Rust di rust/ butuh cargo/rustc untuk build. Tanpa API key, tanpa kartu.
---

# 1000 Gaya Animasi

Katalog 1000 gaya animasi unik yang dibangun sistematis: 25 keluarga gaya
(kinetic hitam, panel teknis, whiteboard, Swiss poster, riso, komik pop,
pixel retro, isometrik, blueprint, kolase kertas, peta, data-viz, manim
matematika, neon cyber, pastel, cat air, tinta wash, wayang siluet,
rubber-hose, manga, trailer film, chat story, dashboard UI, poster warna,
minimalis editorial) x 8 palet x 5 gerakan masuk. Font, transisi, dan gaya
caption diturunkan deterministik per entri. Referensi konsep dari repo GitHub
tercatat di `references/github-referensi.md` beserta lisensinya; hanya konsep
yang dipelajari, tidak ada kode/aset yang disalin.

Dua gaya bernama hasil clone yang sudah dinilai pengguna:

- `gaya-0001` kinetic hitam-kuning maskot caption karaoke — latar hitam,
  judul kuning-putih, maskot orisinal di pojok, kartu tokoh gelombang suara,
  caption karaoke sorotan kuning.
- `gaya-0002` panel biru gelap komponen caption oranye — latar biru gelap
  bertitik, label oranye, panel diagram kabel titik data, chip layanan,
  caption karaoke sorotan oranye.

## Alur clone gaya dari video referensi

1. Tonton/inspeksi video referensi: catat latar, palet, tipografi, elemen
   tetap (maskot, label, angka), pola adegan, gerakan masuk, transisi, dan
   gaya caption.
2. Petakan elemen itu ke katalog: cari keluarga terdekat dengan
   `scripts/cari_gaya.py --keluarga <keluarga>` atau `--topik <topik>`.
3. Render contoh pendek 6–12 detik dari gaya terpilih, kirim untuk dinilai
   sebelum render penuh.
4. Setelah disetujui, buat versi penuh dengan naskah dan suara pengguna;
   caption karaoke mengikuti timing suara.
5. Maskot, logo, dan merek di video referensi diganti versi orisinal.
   Gaya boleh ditiru, identitas visual orang jangan disalin.

## Script Python

Semua di `scripts/`, katalog di `assets/katalog-1000-gaya.json` (+ CSV).

```bash
~/workspace/editing-pro-venv/bin/python scripts/generate_katalog.py          # tulis ulang katalog JSON+CSV
~/workspace/editing-pro-venv/bin/python scripts/validasi_katalog.py          # buktikan tepat 1000 unik
~/workspace/editing-pro-venv/bin/python scripts/cari_gaya.py --keluarga panel-teknis
~/workspace/editing-pro-venv/bin/python scripts/cari_gaya.py --topik teknologi --limit 5
~/workspace/editing-pro-venv/bin/python scripts/cari_gaya.py --id gaya-0002  # detail satu gaya
~/workspace/editing-pro-venv/bin/python scripts/cari_gaya.py --acak --seed 7 # gaya acak untuk inspirasi
~/workspace/editing-pro-venv/bin/python scripts/render_contoh.py \
  --id gaya-0002 --durasi 6 --judul "3 CPU GRATIS" \
  --caption "Tiga CPU gratis dijaga selalu aktif" --out /tmp/contoh.mp4
```

Render contoh: vertikal 720x1280, 30 fps, H.264+AAC, tanpa suara narator
(senyap) — suara ditambahkan pada produksi penuh sesuai naskah pengguna.

## CLI Rust

Di `rust/`, tanpa dependensi eksternal, membaca katalog JSON yang sama.

```bash
cd rust && cargo build --release
./target/release/gaya-animasi validasi
./target/release/gaya-animasi cari panel-teknis
./target/release/gaya-animasi detail gaya-0002
./target/release/gaya-animasi daftar 5
```

## Aturan

- Vertikal 720x1280 untuk contoh, 1080x1920 untuk final bila diminta.
- Contoh pendek dulu untuk dinilai; jangan render penuh tanpa persetujuan gaya.
- Jangan menyalin maskot, logo, merek, atau aset dari video/repo referensi.
- Tanpa API key, tanpa kartu, lokal saja; jangan upload/publish tanpa perintah.
- Laporkan hasil verifikasi nyata: jumlah gaya, durasi, dimensi, codec, ukuran.
