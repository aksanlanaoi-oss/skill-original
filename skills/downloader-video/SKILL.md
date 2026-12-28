---
name: downloader-video
description: Unduh video publik milik sendiri/berizin/CC dengan yt-dlp resmi untuk diedit. Pakai saat pengguna memberi tautan YouTube/platform video dan meminta download/edit.
---

# Downloader Video

Tool: yt-dlp resmi (Unlicense) di `~/workspace/downloader-venv/bin/yt-dlp`.
Versi terverifikasi 2026-12-25: 2026.12.12. Update: pip install -U yt-dlp di venv itu.

## Aturan hak pakai (wajib berurutan)

1. Identifikasi dulu TANPA mengunduh: `yt-dlp --simulate --dump-json URL`
   → judul, channel, durasi, lisensi, tanggal, resolusi maksimum.
2. Hanya unduh/edit bila video milik pengguna sendiri (channel-nya), lisensi
   Creative Commons, atau ia menyatakan punya izin. Channel orang lain +
   lisensi standar → jangan unduh untuk edit/posting ulang; laporkan
   metadata dan minta konfirmasi. Alternatif sah: reaksi dengan komentar
   pengguna, kutipan pendek ulasan berkredit, video orisinal gaya sama.
3. Dilarang: bypass DRM/login/paywall/age-gate, cookies akun pengguna, situs
   downloader pihak ketiga, mengunduh playlist tanpa diminta.
4. Unduh kualitas terbaik wajar maks 1080p:
   `yt-dlp -f "bv*[height<=1080]+ba/b[height<=1080]" --merge-output-format mp4
   --write-info-json --no-playlist -o "sumber.%(ext)s" URL`
   Simpan sumber apa adanya + info.json sebagai bukti asal; file asli tidak ditimpa.
5. Catat di laporan edit: judul, channel, tanggal unggah, lisensi, dasar hak pakai.

## Kasus tercatat

- 2026-12-25: J55uK_wz7Ig "Kegiatan bocah desa", channel MAULANA Entertainment
  (channel pengguna sendiri), unggah 2018-10-09, durasi 944 dtk, maks 480p,
  deskripsi "Permainan tradisional". Hak pakai: milik sendiri.
