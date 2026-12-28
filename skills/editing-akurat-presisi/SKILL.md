---
name: editing-akurat-presisi
description: Editing presisi terukur untuk pengguna — potong frame-accurate, SFX tepat di frame kontak, beat sync, subtitle word-timestamp, loudness, QC angka vs target. Pakai bersama editing-video-profesional (gaya/story) dan sound-design-profesional (resep bunyi); skill ini yang mengukur dan membuktikan ketepatannya.
---

# Editing Akurat Presisi

Skill orisinal asisten untuk pengguna (2026-12-25), dibuat setelah pengguna menilai
SFX Warrior/Maftuh "jelek" dan meminta "install skill agar kamu akurat
dalam editing". Akar masalah yang diakui: penempatan SFX dari inspeksi
frame 1 fps (bisa meleset ±500 ms), segmen dipilih dari skor gerak kasar,
subtitle deskriptif tanpa word timestamp, loudness di bawah target.
Skill ini mengubah "kira-kira pas" menjadi angka yang diukur dan dilaporkan.

Contoh konkret dulu (cara menjelaskan ke pengguna): pukulan di frame 135
(4,500 dtk pada 30 fps) harus bunyi di 4,500 dtk ±33 ms, bukan "sekitar
detik 4-5". Itulah presisi: setiap titik kritis punya target angka,
diukur, lalu dilaporkan lolos/gagal.

## Kandidat eksternal yang diperiksa (2026-12-25)

- ecliptic-ai/skills@beat-sync-video-editing (2K install): planner-nya
  butuh GEMINI_API_KEY dan lisensi repo tidak konsisten antar katalog
  (MIT vs tidak ada LICENSE) → DITOLAK.
- buruviqis88/agent-skills-kit@video-scene-detection (7K install),
  calesthio/generative-media-skills@audio-mixing-mastering,
  aimvgg/claude-video-editing-skills@check-video-render,
  zaddy99999/video-editing-skills@auto-cut: lisensi/isi belum terverifikasi
  dari sumber primer; clone repo pihak ketiga butuh konfirmasi pengguna dengan
  kata-kata biasa dulu (aturan zip/kode unduhan). BELUM diinstall.
- ElevenLabs SFX dan sejenisnya: berbayar/API key → DITOLAK.
- Kesimpulan: kemampuan presisi dibangun orisinal di atas tool lokal yang
  sudah terbukti (di bawah), bukan menunggu skill eksternal.

## Toolbox terverifikasi (lokal CPU, tanpa kartu/API key)

- editing-pro-venv (Python 3.11): OpenCV 5.1.0.95, PySceneDetect 0.7.4
  (+CLI `scenedetect`), OpenTimelineIO 0.18.1, auto-editor 31.13.0,
  MoviePy 2.2.1, polysync 0.3.0, numpy/scipy.
  BARU 2026-12-25: pysubs2 1.8.1 (MIT, tulis/baca ASS/SRT presisi ms),
  srt 3.5.3 (MIT, parse/compose SRT), ffmpeg-normalize 1.46.8 (MIT,
  loudnorm EBU R128 dua pass). Ketiganya terverifikasi import + proses nyata.
- sound-design-venv: librosa 0.11.0 (beat/onset), pyloudnorm 0.2.0
  (LUFS/true peak), pedalboard 0.9.26 (GPLv3, tool lokal), pyrubberband,
  soundfile, noisereduce.
- whisper-venv: faster-whisper 1.2.1, model small/tiny sudah ter-cache,
  word_timestamps=True untuk timing per kata.
- ffmpeg/ffprobe 9.1: loudnorm, blackdetect, freezedetect, silencedetect,
  astats, cross-correlation via asendcmd/aresample; waveform/scopes.

## Workflow terukur

### 1. Ingest — kenali jam footage-nya
- ffprobe tiap sumber: fps r_frame_rate vs avg_frame_rate (beda = VFR),
  timebase, resolusi, sample rate audio, durasi video vs audio.
- VFR atau fps campuran → konversi CFR dulu (`-vf fps=30 -vsync cfr`)
  sebelum edit presisi; catat frame yang diduplikasi/dibuang.
- Konversi wajib di kepala: frame N pada F fps = N/F detik;
  sampel audio = detik × sample rate. 1 frame 30 fps = 33,3 ms;
  1 frame 24 fps = 41,7 ms. Semua toleransi dinyatakan dalam frame DAN ms.
- Sumber tidak pernah ditimpa; kerja dari salinan/proxy, render dari asli.

### 2. Potong frame-accurate
- PySceneDetect (ContentDetector, threshold dicatat) untuk daftar shot;
  titik potong diverifikasi dengan frame berurutan ±5 frame di sekitarnya
  (contact sheet), bukan percaya timestamp detektor mentah.
- Cek tidak ada frame hitam/flash/orphan (1-2 frame sisa shot lama) di
  tiap sambungan: blackdetect + lihat frame pertama/terakhir tiap segmen.
- J/L cut terukur: audio masuk 0,3-0,7 dtk sebelum/sesudah gambar,
  dinyatakan dalam ms di catatan edit, bukan "sedikit lebih awal".
- Potong di aksi: titik potong dipilih di frame gerak tercepat supaya
  sambungan tersembunyi; buktikan dengan motion-energy per frame.

### 3. Sinkronisasi SFX kontak (pelajaran Warrior)
- DILARANG menempatkan SFX kontak dari inspeksi 1 fps. Wajib analisis
  30 fps: frame differencing / optical flow OpenCV pada ROI subjek,
  kurva motion-energy per frame; kontak ≈ puncak energi yang diikuti
  penurunan tajam (gerak berhenti/berbalik saat kena).
- Jujur soal batas: motion-energy adalah proksi kontak, bukan mata.
  Kandidat kontak diverifikasi visual pada frame berurutan ±3 frame
  sebelum SFX dikunci; bila ragu, laporkan rentang ketidakpastian ms.
- Transient audio asli (bila ada) jadi saksi kedua: onset librosa di
  sekitar kontak visual; dua saksi sepakat ≤1 frame = kunci.
- Target: |offset SFX − kontak| ≤ 1 frame (33 ms @30fps). Laporkan
  offset tiap kejadian dalam ms, sebelum vs sesudah koreksi.
- Whoosh ayunan berakhir tepat sebelum kontak (0-50 ms sebelumnya),
  transient pukulan mulai di frame kontak, bukan sesudahnya.

### 4. Beat sync
- librosa beat_track + onset_detect pada musik final (bukan sumber mentah
  bila musik ditambah belakangan). Grid beat disimpan sebagai daftar detik.
- Potong/zoom/punch-in digeser ke beat terdekat; laporkan deviasi ms
  tiap potongan (sebelum digeser vs sesudah). Target deviasi ≤50 ms
  untuk potongan ritmis; potongan cerita boleh off-beat asal disengaja
  dan dicatat alasannya.
- Footage tanpa musik stabil (vlog ambient): katakan beat tidak andal,
  pakai onset kejadian (klik, sorak, sentilan) sebagai jangkar ritme,
  jangan mengarang BPM.

### 5. Subtitle akurat
- faster-whisper word_timestamps=True; cue dibangun dari timing kata,
  bukan dari tebakan segmen. Koreksi ejaan/nama boleh, timing tidak
  digeser tanpa alasan terukur.
- Batas baca: CPS (karakter per detik) ≤20 untuk dewasa, ≤17 anak;
  maks 2 baris × 42 karakter; durasi cue 1,0-7,0 dtk; jeda antar-cue
  ≥80 ms; tidak ada cue tumpang tindih. Laporkan CPS tiap cue uji.
- Tulis ASS/SRT dengan pysubs2 (presisi ms), cek subtitle tidak terpotong
  safe zone pada frame contoh sebelum render penuh.
- Dialog tertutup musik/tidak jelas: subtitle deskriptif jujur berkurung
  siku, JANGAN mengarang dialog. Itu batas footage, dinyatakan apa adanya.

### 6. Audio akurat
- Target platform: −14 LUFS-I TikTok/YouTube, −16 LUFS-I film/letterbox;
  true peak ≤ −1,0 dBTP; LRA dilaporkan. Ukur dengan pyloudnorm pada
  file jadi hasil decode ulang, bukan pada mix sebelum encode.
- ffmpeg-normalize (EBU R128 dua pass) untuk normalisasi akhir bila
  loudness meleset >0,5 LU dari target; limiter tidak boleh jadi alasan
  loudness jauh di bawah target — perbaiki gain staging dulu.
- Ducking terukur: musik turun 8-14 dB di bawah dialog, attack/release
  dicatat; ukur loudness segmen dialog vs musik-solo vs klimaks.
- Sync audio-video: cross-correlation audio hasil vs audio sumber untuk
  membuktikan tidak ada geser; offset dilaporkan dalam sampel dan ms.
  Offset >10 ms pada dialog = gagal, perbaiki sebelum kirim.

### 7. Gambar akurat
- Aspect ratio dan letterbox dihitung, bukan dikira: 2.39:1 dalam
  1920×1080 = gambar 1920×803, bar 138/139 px; subtitle di bar bawah
  harus muat dengan margin terukur.
- Safe zone vertikal: hindari 250 px bawah, 120 px kanan (UI TikTok);
  teks penting dicek pada frame contoh.
- Warna: scopes dasar (histogram/waveform ffmpeg), kulit tidak oranye/
  hijau; grain diuji pada frame detail (wajah/teks) — bila detail
  tertelan, turunkan grain, jangan klaim "film look" menutupi cacat.
- freeze/black detect pada file jadi; freeze sah hanya bila disengaja
  (kartu judul) dan dicatat timestamp-nya.

### 8. QC akhir wajib (tidak boleh dilewati)
Checklist angka vs target, semua pada file jadi:
1. ffprobe: durasi, resolusi, fps CFR, codec, sample rate — sesuai spec?
2. loudnorm/pyloudnorm: LUFS-I, true peak, LRA — dalam toleransi?
3. blackdetect + freezedetect + silencedetect — hanya yang disengaja?
4. Offset SFX kontak terburuk (ms) dan deviasi beat terburuk (ms).
5. CPS subtitle tertinggi; cue tumpang tindih = 0.
6. Cross-correlation sync audio-video offset (ms).
7. Contact sheet frame berurutan di titik kritis dilihat mata.
Laporan QC menyebut tiap angka dan lolos/gagal. Klaim "selesai" tanpa
angka QC adalah cacat proses (pelajaran 2026-12-25).

## Aturan tetap untuk edit pengguna berikutnya
1. SFX kontak selalu dari analisis 30 fps + verifikasi frame, toleransi
   ≤1 frame, offset dilaporkan.
2. Sampel A/B kecil dulu untuk teknik/resep baru; film penuh hanya
   setelah pengguna menilai sampel.
3. Loudness diukur pada file jadi; meleset >0,5 LU diperbaiki, bukan
   dijelaskan pergi.
4. Subtitle dari word timestamp; yang tidak terdengar tidak dikarang.
5. Tanpa musik baru kecuali pengguna meminta; SFX orisinal/sintesis atau
   CC0 terverifikasi per file.
6. Laporan akhir: contoh konkret dulu, angka sebelum vs sesudah,
   kekurangan jujur, baru istilah teknis.

## Putaran kedua — dependensi kreator clean-room (2026-12-25)
Skill pendamping baru: `editing-kreator-cleanroom` (pengganti orisinal
alat berbayar/berat, tanpa menyalin kode mereka). Ambang baru:
- Kontak SFX: konsensus pose MediaPipe + optical flow Farneback;
  sepakat ≤2 frame dipakai, tidak sepakat kembali ke proksi + tandai
  ketidakpastian. Pose tunggal di kerumunan tidak dipercaya sendirian
  (uji Warrior median selisih 200 ms, deteksi 85,6%).
- Stabilisasi vidstab wajib diukur jitter phase-correlation di luar
  jump cut; target jerk RMS turun ≥15% tanpa warp terlihat.
  Terbukti Warrior −36%, Maftuh −16%.
- Ducking musik: stem-lite HPSS (harmonik depth 0,55) bila stem neural
  tidak tersedia; laporkan penurunan energi harmonik dB (−1,83 dB uji).
- Onset kejadian dari detector flux orisinal hop 1 ms; geseran dari
  perkiraan visual dilaporkan per kejadian.
- Alignment subtitle: refinement VAD energi; uji sintetis error median
  31→0 ms adalah batas atas, bukan janji audio lapangan.
- Safe-zone vertikal dari centroid pose; <80% frame di zona tengah
  wajib reframe mengikuti subjek.
Dependensi: creator-venv mediapipe 0.10.21 + opencv-contrib 4.11
(Apache-2.0). MediaPipe 1.5.0 gagal libEGL di VM ini. Demucs/stable-ts/
WhisperX/YOLO ditolak: PyTorch berat + RAM bebas ±0,5 GB + token gated.

## Pelajaran pengguna 2026-12-25 — presisi bukan pengganti rasa
SFX kontak yang terukur akurat tetap ditolak pengguna ("Jelek semua",
"Tanpa sound efek saja") untuk Warrior/Maftuh. Aturan: default audio
asli tanpa SFX tambahan pada footage anak/vlog pengguna kecuali diminta
eksplisit; presisi dipakai untuk potongan, subtitle, loudness, sync —
bukan untuk membenarkan bunyi tambahan yang terdengar palsu.
