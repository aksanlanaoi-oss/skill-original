---
name: kartun-2d
description: Bikin video kartun 2D anak-anak orisinal gaya kampung — rig karakter SVG bagian bernama, mulut A–H lip sync ikut timing kata, kedip/lambai/lompat, dialog Bahasa Indonesia/Vietnam suara edge-tts, render vertikal 1080×1920 (uji 540×960) lokal atau Kaggle CPU. Karakter bawaan Bimo (rambut keriting, kaos teal) dan Sari (kepang dua, gaun magenta) adalah karakter orisinal. Pakai saat pengguna minta kartun anak 2D, episode dialog dua anak, atau maskot kartun bicara. Bukan untuk meniru karakter berhak cipta pihak ketiga.
---

# Kartun 2D — karakter orisinal Bimo & Sari

Skill orisinal asisten untuk pengguna, dibangun clean-room di atas SVG + GSAP +
edge-tts + Chromium headless + FFmpeg. Boleh dipakai komersial oleh pengguna
(promo, konten monetisasi, jasa); video hasilnya milik pengguna. Komponen
pihak ketiga tetap pada lisensinya: GSAP 3.14.2 (standard license
GreenSock, `lib/gsap.min.js`), FFmpeg/Chromium sesuai build, suara
edge-tts adalah suara TTS Microsoft Edge.

## Batas hak cipta — wajib

JANGAN membuat/menyalin karakter, nama, desain khas, logo, atau episode
milik pihak ketiga (mis. Upin & Ipin milik Les' Copaque: kembar botak
jambul spiral, baju khasnya), apalagi untuk konten komersial. Yang dibuat
di sini selalu karakter orisinal dengan nama, rambut, dan baju yang jelas
berbeda. Gaya umum "kartun anak kampung" boleh; identitas karakternya
tidak. Kalau pengguna minta karakter terkenal, tawarkan versi orisinalnya
dengan ramah, jangan diam-diam meniru.

## Tokoh bawaan (orisinal, boleh diganti desainnya)

- **Bimo** — anak laki-laki, rambut keriting hitam, kaos teal garis
  kuning, celana pendek navy, sepatu merah. Suara `id-ID-ArdiNeural`
  pitch +45Hz.
- **Sari** — anak perempuan, kepang dua ikat pink, gaun magenta polkadot
  putih, sepatu kuning. Suara `id-ID-GadisNeural` pitch +35Hz.
- Latar bawaan: kampung — langit, matahari, awan, bukit, dua rumah,
  pohon berbuah, jalan tanah, rumput dan bunga, semua digambar kode.

## Alur bikin episode

1. **Dialog dulu.** Tulis `dialog.json`: daftar baris
   `{"speaker":"bimo"|"sari","voice":...,"pitch":...,"rate":"+15%","text":"..."}`.
   Kalimat pendek, satu ide per baris. Hindari tanda seru beruntun
   (edge-tts memberi jeda panjang sesudahnya).
2. **Suara + jadwal.**
   `~/workspace/whisper-venv/bin/python scripts/dialog-ke-audio.py dialog.json dialog.wav jadwal.json`
   Menghasilkan audio campuran dan `jadwal.json` (start/durasi aktual +
   timing per kata WordBoundary). Transport websockets dipakai karena
   aiohttp bawaan edge-tts gagal lewat proxy VM ini — sudah ditangani
   script, jangan ganti ke CLI edge-tts biasa.
3. **Komposisi.** Salin `templates/dua-anak-ngobrol.html`, ganti token
   `__JADWAL_JSON__` dengan isi `jadwal.json`. Struktur `lib/gsap.min.js`
   harus tetap relatif `../lib/` dari folder template.
4. **Render.** Lokal:
   `python3 scripts/render.py komposisi.html hasil.mp4 --durasi <total> --fps 24 --lebar 540 --tinggi 960 --audio dialog.wav`
   Serah akhir naikkan `--lebar 1080 --tinggi 1920 --fps 30`.
   Render berat / atas perintah pengguna: Kaggle CPU — upload paket
   (template terisi jadwal + `lib/` + `scripts/render.py` + audio) sebagai
   dataset PRIVATE akun akun-kaggle, kernel script PRIVATE
   `enableGpu:false`, `enableInternet:true` (untuk install Chromium bila
   belum ada), output MP4 di `/kaggle/working`. Audio dibuat lokal dulu,
   jangan andalkan internet kernel untuk TTS.
5. **Verifikasi.** `python3 scripts/cek-video.py hasil.mp4 --frame-ke frame/`
   lalu lihat frame-nya sendiri: karakter utuh, mulut terbuka saat bicara,
   subtitle terbaca dan tidak menutup karakter, tidak ada frame kosong.
   Laporkan durasi/dimensi/codec/audio dari ffprobe, bukan perkiraan.

## Rig karakter (di template)

Bagian bernama per tokoh: `.kepala`, `.mata-kiri/.mata-kanan`,
`.mulut-0..7` (bentuk A–H: rapat, gigi, terbuka, lebar, O, OO, F/V, L),
`.lengan-kiri/.lengan-kanan` (pivot bahu), `.kaki-kiri/.kaki-kanan`,
`.bayangan`. Animasi deterministik `seek(t)` / `?t=detik`:

- **Lip sync** dari timing kata jadwal: mulut berganti pola A–H tiap
  ±0,115 dtk hanya di dalam rentang kata, diam (A) di jeda antar kata.
  Ini pengganti Rhubarb yang tidak perlu binary tambahan; Rhubarb hanya
  bila suatu saat perlu viseme dari audio rekaman manusia.
- **Kedip** tiap ±2,9 dtk offset beda per tokoh; **idle** bob halus;
  **lambai** tangan luar di awal baris bicara; **lompat** di pembuka dan
  penutup; kepala miring ke lawan bicara saat mendengar, mengangguk kecil
  saat bicara; layangan naik menjelang akhir (ganti/buang sesuai cerita).
- Subtitle otomatis dari jadwal: nama penutur berwarna + teks terbungkus
  maksimal 2 baris di kotak bawah.

Menambah tokoh/pose: duplikasi pola `karakterSVG()` dengan palet dan
gaya rambut berbeda jelas, daftarkan di `TOKOH`, panggil
`animasiTokoh(id, t, fase)`. Pose baru = fungsi jendela waktu
`jendela(t, mulai, selesai, fade)` + rotasi pivot bagian terkait.
Jangan animasikan layout; hanya transform.

## Dependensi (semua lokal, tanpa kartu/API berbayar)

- GSAP 3.14.2 — `lib/gsap.min.js` di dalam skill ini.
- Chromium headless (Playwright cache `~/.cache/ms-playwright`) —
  render frame; di Kaggle diinstall kernel bila belum ada.
- FFmpeg + ffprobe — gabung frame/audio, verifikasi.
- Python 3.11 `~/workspace/whisper-venv` — edge_tts + websockets untuk
  suara; script render/cek hanya pustaka standar.
- Node tidak wajib untuk template ini.

## Episode aksi: layangan lalu kelereng (teruji 2026-12-24)

`templates/layangan-kelereng.html` — pose kunci pose-to-pose per tokoh
(`POSE`: posisi, jongkok, condong, sudut lengan/kaki, kepala, mata),
prosedural lari/jalan/tarik-ulur tali/menggulung/tepuk/lompat
squash-stretch, tali layangan kurva melengkung dari tangan pemegang
gulungan, dan kelereng fisika **Matter.js** (`lib/matter.min.js`,
paket npm matter-js 0.20.0 MIT dari skill `matterjs-physics`) yang
di-precompute langkah tetap 60 Hz di awal halaman supaya `seek(t)`
deterministik. Beat aksi disinkronkan ke timing kata aktual jadwal
(kata "lepas"/"sentil"), bukan tebakan. Skill pendukung gerakan yang
terinstall: `animate-characters` (codepawl/creator-generalist, MIT),
`animator-traditional` + `anticipation-payoff` + `physics-intuition` +
`timing-mastery` + `naturalistic-motion` + `character-appeal`
(dylantarre/animation-principles, MIT) — semuanya murni panduan, tanpa
dependensi kode; `matterjs-physics` (mengto/skills, MIT) dependensinya
paket matter-js lokal. Render Kaggle CPU: satu browser Playwright,
`kartunSeek(t)` per frame, screenshot, FFmpeg — jauh lebih cepat
daripada meluncurkan Chromium per frame.

## Contoh teruji

`examples/dialog-contoh.json` → `examples/dialog-contoh.wav` +
`examples/jadwal-contoh.json` → render Kaggle CPU
`examples/contoh-bimo-sari.mp4` (vertikal 540×960, dialog layangan).
Episode berikutnya cukup pengguna kasih cerita/dialognya; nama tokoh dan
latar bisa diganti selama tetap orisinal.

## Catatan GPU (2026-12-25)
Kartun 2D ini pekerjaan ringan: tetap CPU (Kaggle CPU), `enableGpu:false`
tetap benar. GPU hanya untuk editing/animasi berat sesuai aturan di
`~/workspace/your_files/gpu-editing-animasi/README.md` dan bab GPU
skill editing-video-profesional.
