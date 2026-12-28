---
name: cinema-film-1969
description: Edit video jadi film bioskop gaya 1969 — intro studio, letterbox 2.39:1, grade Eastmancolor/Technicolor, grain/halation, kamera keyframe, subtitle serif bar bawah, SFX pukul orisinal, otomasi volume musik asli. Pakai saat pengguna minta cinema movie / film lama / Kreator Entertainment.
---

# Cinema Film 1969

Skill orisinal asisten untuk pengguna (2026-12-25). Fondasi: editing-video-profesional
(keyframe, QC, GPU berat-saja). Semua aset di folder skill ini dibuat sendiri
atau OFL/CC0 tercatat; tanpa AI generation, tanpa LUT/SFX berlisensi abu-abu.

## Aturan pengguna yang mengikat

1. **Tidak ada musik baru** kecuali pengguna eksplisit meminta. Intro memakai
   whoosh sound-design non-musik atau potongan musik asli video; penutup
   memakai ekor musik asli. Fanfare sintesis di `scripts/intro_kreator.py`
   hanya opsi bila diminta — default diganti `templates/intro-whoosh.wav`.
2. **Efek audio pukul dibuat** untuk adegan kontak/pertempuran: SFX orisinal
   prosedural, sinkron frame kontak, variasi tiap pukulan.
3. **Volume musik asli diatur enak**: ducking di bawah dialog, swell klimaks,
   fade halus berkruva. Musik menyatu di mix tidak diklaim bisa dipisah stem.
4. GPU hanya pekerjaan berat bila kuota ada (benchmark dulu, estimasi,
   laporkan). Uji pendek CPU lokal. Tanpa kartu/AI upscale/generation.
5. Sumber resolusi rendah di-upscale Lanczos biasa; nyatakan jujur ketajaman
   terbatas sumber. File asli tidak pernah ditimpa.
6. Subtitle tidak mengarang dialog. Audio dialog tidak jelas tertutup musik/
   teriakan → subtitle deskriptif [musik]/[teriakan] jujur, atau transkrip
   hanya bagian yang benar-benar jelas. Jangan dobel dengan teks terbakar.

## Aset terinstall

- Font OFL dari google/fonts: Cinzel (judul/intro), Playfair Display,
  EB Garamond (subtitle) di `assets/fonts/` + LICENSE masing-masing.
- LUT prosedural orisinal `assets/luts/`: eastmancolor-1969 (hangat,
  highlight emas, bayangan teal-cokelat), technicolor-1969 (jenuh),
  faded-print-1969 (pudar). Generator `scripts/buat_aset.py`. Urutan .cube:
  red tercepat — salah urutan membuat kulit biru, selalu cek still.
- Overlay prosedural `assets/overlays/`: debu-goresan, light-leak,
  anamorphic-flare, debu-emas, vignette. Generator sama.
- Intro `templates/intro-kreator-entertainment.mp4` 4,5 dtk 1920×1080:
  MAULANA ENTERTAINMENT serif emas, anticipation-overshoot-settle, garis
  emas mengembang, sapuan cahaya, debu emas, grain. Audio diganti whoosh.
- ffmpeg 9.1 (lut3d, noise, gblur/blend halation, vignette, rgbashift,
  ass, sidechain/limiter/loudnorm, frei0r tersedia tapi plugin tidak ada —
  jalur ffmpeg murni yang terbukti). G'MIC tidak diinstall (GUI/paket besar
  tanpa sudo); tidak dibutuhkan. SoX 14.4.2 lokal untuk reverb/tempo bila perlu.

## Workflow

1. **Inspeksi sumber**: ffprobe, contact sheet tersebar dilihat sendiri,
   kenali adegan, teks terbakar, bahasa, kualitas. Audio: loudness segmen,
   silence detect, transkrip faster-whisper untuk menilai kejelasan dialog.
2. **Intro studio** 4–5 dtk + kartu judul serif gaya lama, dissolve optik.
   Kredit jujur: "Dipersembahkan oleh Kreator Entertainment" — presentasi,
   bukan klaim hak cipta footage kiriman.
3. **Letterbox 2.39:1** dalam master 1920×1080 (gambar 1920×803, bar 138px).
   Crop dari skala 2048 supaya kamera editing punya ruang gerak.
4. **Kamera editing keyframe**: push-in/pan crop berkruva easing lambat
   (ekspresi sin/exp), gate weave ±1,5px. Shot yang sudah bergerak handheld
   jangan ditambah gerak kasar.
5. **Grade**: lut3d Eastmancolor → halation (split, gblur sigma 16, blend
   screen 0,16) → rgbashift tipis → grain noise alls=9 hidup → flicker
   brightness ±0,005 → vignette. Cek still sebelum/sesudah: kulit dan
   langit tetap masuk akal, grain tidak menelan detail/subtitle.
6. **Overlay**: debu/goresan alpha rendah sepanjang film; light leak hangat
   berkala sangat tipis di transisi; anamorphic flare hanya shot matahari.
7. **Subtitle serif bar bawah**: preset ASS EB Garamond 54, krem
   &H00E8F2FF, outline lembut, MarginV 34, margin samping 240. Terbakar
   setelah pad. Simpan .srt terpisah. Offset = intro+judul−2×dissolve
   bila timing SRT terhadap film final; pipeline membakar terhadap segmen
   utama, jadi SRT sumber tanpa offset.
8. **Penutup**: kartu TAMAT + kredit, ekor musik asli fade out.
9. **Export**: master 1920×1080/30 H.264 CRF18 + AAC 192k; kirim
   1280×720 CRF24 maxrate 1100k (7 menit ≈ 45–55 MB). Contact sheet.
10. **QC dua putaran**: frame intro/judul/tiap adegan/subtitle/transisi/
    TAMAT dilihat; ffprobe; loudness −14 s.d. −16 LUFS, true peak ≤ −1;
    black/freeze; subtitle tidak dobel dan terbaca di HP.

## Bab: Sound design pukul/pertempuran

- Deteksi kontak: puncak gerak visual (frame-diff OpenCV) + puncak audio
  asli + inspeksi frame contoh. Puncak gerak juga menangkap kamera lari —
  batasi ke segmen aksi hasil inspeksi contact sheet, jarak min ±2,4 dtk,
  jangan asal tabur. `scripts/sfx_pukul.py` membaca JSON puncak.
- Sintesis orisinal: whoosh ayunan (noise terfilter, mulai 0,20 dtk sebelum
  kontak), thud hantaman (sine pitch-drop 82→38Hz + kulit noise), dentang
  logam (resonansi inharmonik 620Hz × rasio 1/1,48/2,09/2,94/4,2), jatuh
  tanah (thud rendah + gesekan). Variasi pitch 0,86–1,18, gain mengikuti
  skor gerak, pan acak ±0,55. Hall echo 55/110/190ms gaya 1969.
- Mixing: SFX di bawah dialog, tidak kartun/gore, limiter 0,89 sebelum
  loudnorm. Audio asli yang sudah punya efek bagus hanya diperkuat.
- QC: daftar timestamp/jenis/gain disimpan JSON; waveform tidak clipping;
  cek sinkron di frame kontak contoh.

## Bab: Otomasi volume musik asli

- Petakan struktur: dialog/setup, perjalanan, aksi, klimaks, tenang, penutup
  dari contact sheet + loudness segmen + transkrip. Musik menyatu di mix:
  olah gain/EQ/dinamika, jangan klaim stem terpisah, jangan tumpuk musik baru.
- Kurva gain halus sigmoid antar titik cerita (`--kurva-volume "t:gain,..."`
  di pipeline, transisi ±1,4 dtk anti-pumping): dialog/setup ±0,70
  (−3 dB relatif), aksi 1,0, klimaks 1,06, tenang 0,78, penutup fade.
  Ducking penuh −8 s.d. −14 dB hanya bila musik stem terpisah dari dialog.
- EQ carve statis halus: −2 dB di 300Hz, +1,5 dB di 3,2kHz kejelasan suara;
  highpass 70Hz; echo hall sangat tipis 48/96ms; limiter + loudnorm
  I=−15 TP=−1,2. Crossfade mengikuti dissolve gambar (acrossfade 0,7 dtk).
- QC: loudness segmen dialog vs aksi vs klimaks diukur terpisah; tidak ada
  pumping; dialog/teriakan tetap paling jelas; laporkan titik duck/swell.

## Pipeline satu perintah

```
~/workspace/editing-pro-venv/bin/python \
  ~/.claude/skills/cinema-film-1969/scripts/cinema1969.py VIDEO \
  --srt SUB.srt --outdir DIR --judul "PERANG BADAR" \
  --sfx sfx-pukul.wav --kurva-volume "0:0.72,35:1.0,170:1.05,320:0.8,390:0.95" \
  --preview-detik 10   # benchmark dulu; estimasi >25 menit -> Kaggle GPU
```
Tanpa `--preview-detik` render penuh: intro+judul+utama+TAMAT dissolve,
master + kirim + contact sheet.

## Kejujuran batas

Grade/efek/kamera di atas footage apa adanya tidak mengubahnya jadi footage
film 1969 asli; sumber 480p tetap lembut setelah upscale. Rasa cinema datang
dari letterbox, warna, grain, ritme, dan suara — dinilai pengguna dari klip nyata.
