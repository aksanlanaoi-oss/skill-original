---
name: editing-video-profesional
description: Keahlian editing video profesional end-to-end untuk pengguna — story, ritme, keyframe/easing, warna, audio, subtitle, QC. Pakai saat mengedit footage jadi video final (terutama vertikal 1080×1920), bukan saat membuat animasi dari nol (itu hyperframes/kartun-2d/blender).
---

# Editing Video Profesional

Skill orisinal asisten untuk pengguna (2026-12-25), disusun dari praktik editing umum
dan pelajaran proyek pengguna. Fondasi prinsip gerak: timing-mastery,
anticipation-payoff, naturalistic-motion, animate-characters, html-anime-timing.
Toolbox teknis: ffmpeg_video, advanced_video_editing, video_editing (katalog
79 skill global), motion_graphics, hyperframes_animation.

## Aturan emas pengguna (tidak boleh dilanggar)

1. Vertikal 1080×1920 dari awal kecuali diminta lain. Safe zone TikTok:
   teks penting di tengah, hindari 250px bawah (caption UI) dan 120px kanan
   (tombol aksi).
2. Hook di 1–2 detik pertama: visual/pertanyaan/janji hasil. Tanpa hook,
   penonton pergi sebelum isi.
3. Suara manusia dominan, musik rendah di bawahnya (ducking), true peak
   ≤ −1 dBTP, loudness target −14 LUFS untuk TikTok/YouTube.
4. Subtitle terbaca: font tebal beroutline, maks 2 baris, tidak terpotong
   tepi, sinkron kata.
5. Gerakan linear robotik tanpa easing adalah cacat, kecuali disengaja
   (loop, marquee, gerak mekanis).
6. Jangan klaim selesai sebelum QC file final: ffprobe, frame berurutan
   dilihat, loudness diukur, black/freeze dicek.
7. Uji klip bergerak pendek dulu untuk teknik baru; nilai pada kecepatan
   nyata, bukan still tunggal.

## Workflow editor profesional

1. **Ingest & organisasi** — probe semua file (ffprobe), catat durasi/resolusi/
   fps/audio. Pisahkan footage, audio, grafis, subtitle. Proxy 540×960 untuk
   preview cepat bila sumber berat; render final dari sumber asli.
2. **Selects** — PySceneDetect untuk daftar shot; tandai momen terbaik,
   buang yang goyang/blur/diam. Transcript (faster-whisper) untuk edit
   berbasis teks: potong filler, retake, jeda mati (auto-editor).
3. **Story & struktur** — satu kalimat janji video; susun Establish →
   Develop → Climax → Resolve. Setiap shot harus menjawab: info baru, emosi
   baru, atau transisi. Shot yang tidak menjawab ketiganya dipotong.
4. **Rough cut** — urutan dan durasi kasar dulu, tanpa efek. Tonton utuh
   pada kecepatan nyata; yang terasa drag dipangkas sebelum dipoles.
5. **Fine cut & ritme** — potong di aksi (mid-motion), samakan arah dan
   kecepatan gerak antarshot (continuity), match cut bila bentuk/gerak
   mirip. J-cut: audio shot berikut masuk 0,3–0,7 dtk sebelum gambarnya.
   L-cut: audio shot ini bertahan di atas gambar berikut. Beat sync: potong
   di frasa musik (2/4/8 ketuk), visual terbesar di drop.
6. **Keyframe & motion** — bab utama di bawah.
7. **Warna** — correction dulu (white balance, exposure, kontras; cek
   histogram/waveform/vectorscope ffmpeg), baru grading (look). ACES di
   Blender, LUT .cube via lut3d / haldclut di ffmpeg, curves/eq untuk
   penyesuaian halus. Kulit manusia jangan sampai oranye/hijau.
8. **Audio** — dialog dibersihkan (highpass 80Hz, noise reduction seperlunya,
   EQ, kompresor), musik di-ducking sidechain di bawah suara, SFX seperlunya
   untuk aksen potongan, loudnorm dua pass. Keyframe volume untuk fade dan
   ducking manual bila sidechain terlalu kasar.
9. **Grafis & subtitle** — title/lower-third masuk dengan anticipation +
   overshoot lalu settle; kinetic typography per kata untuk hook; subtitle
   karaoke ASS (\k per kata) dari timing transkrip; lip-sync Rhubarb untuk
   karakter.
10. **Export** — preset platform: TikTok/Reels 1080×1920 H.264 CRF 18–20,
    AAC 48kHz 160–192k, faststart. Master simpan terpisah dari versi kirim.
11. **QC teknis** — ffprobe (durasi/resolusi/fps/codec), loudness + true
    peak terukur, blackdetect/freezedetect bersih, subtitle tidak terpotong,
    frame berurutan di titik keyframe/transisi dilihat, audio tidak clipping.
12. **Arsip** — timeline interchange OpenTimelineIO (.otio, bisa ke EDL/XML),
    script edit + aset + catatan disimpan bersama proyek. File asli tidak
    pernah ditimpa.

## Bab utama: KEYFRAME

Keyframe adalah pose/nilai yang disengaja pada waktu tertentu; editor
profesional mengendalikan apa yang terjadi DI ANTARA keyframe, bukan cuma
titiknya.

### Interpolasi dan kapan dipakai
- **Hold** — nilai diam lalu lompat. Untuk stop-motion, teks per kata,
  pose komik, efek glitch. Salah pakai = terasa patah.
- **Linear** — kecepatan konstan. Hanya untuk loop, marquee, gerak mekanis,
  pan sangat lambat. Untuk gerak yang dirasakan mata sebagai peristiwa,
  linear = robotik.
- **Bezier/ease** — standar profesional. Masuk layar: ease-out (cepat lalu
  melambat settle) cubic-bezier(0.16,1,0.3,1). Keluar: ease-in
  cubic-bezier(0.7,0,0.84,0). Pindah posisi di layar: ease-in-out
  cubic-bezier(0.65,0,0.35,1). Playful/bermerek: overshoot
  cubic-bezier(0.34,1.56,0.64,1).

### Prinsip yang wajib terbaca
- **Pose-to-pose**: tentukan pose kunci dulu (awal, ekstrem, akhir), baru
  in-between. Jangan menganimasi mengalir tanpa pose tujuan.
- **Anticipation**: gerak kecil berlawanan arah sebelum aksi utama
  (title mundur 20px sebelum meluncur masuk; kamera zoom-out tipis sebelum
  punch-in).
- **Overshoot & settle**: melewati target sedikit lalu kembali; memberi
  bobot. Overshoot besar = kartun, kecil = elegan.
- **Squash & stretch**: skala berubah mengikuti kecepatan/impak, volume
  terasa tetap. Untuk grafis/teks, bukan wajah manusia realistis.
- **Follow-through**: bagian lentur (panji, rambut, jubah, ekor teks)
  tertinggal dan berhenti belakangan. Wiggle Bones/cloth di Blender,
  ruas lag prosedural di ffmpeg/GSAP.
- **Arc / motion path**: benda hidup bergerak melengkung, bukan garis lurus.
  Badge/ikon mengikuti busur; kamera pan mengikuti subjek dengan kurva.
- **Stagger**: elemen berkelompok tidak bergerak serentak; geser 2–4 frame
  per elemen.
- **Subframe timing**: di 24/30fps, geser keyframe setengah frame terasa;
  untuk gerak sangat cepat pakai motion blur agar tidak strobing.

### Keyframe per properti
- **Transform**: posisi/skala/rotasi/anchor/opacity. Anchor di titik yang
  masuk akal (teks dari kiri anchor kiri; punch-in anchor di wajah/subjek).
- **Crop & mask reveal**: crop bergerak = kamera semu; mask wipe/circle
  reveal dengan tepi feather; mask mengikuti subjek = tracking/roto
  keyframe per beberapa frame, interpolasi di antaranya.
- **Kamera**: punch-in/pan/zoom selalu berkruva halus, mulai dan berhenti
  tanpa sentakan. Zoom linear konstan terasa amatir kecuali slow push-in
  sangat lambat yang disengaja.
- **Speed ramp**: kurva kecepatan, bukan lompatan. Melambat masuk ke momen
  penting, frame terlambat mendarat di ketuk musik, lalu snap kembali.
  Di ffmpeg: setpts dengan fungsi waktu; jaga audio pitch (atempo/rubberband).
- **Audio**: keyframe volume untuk ducking manual, fade, dan aksen;
  sidechaincompress untuk ducking otomatis di bawah narasi.
- **Warna/efek**: grade berubah mengikuti emosi scene; blur/vignette
  keyframe untuk fokus; jangan menganimasi semua parameter sekaligus.
- **Kinetic typography**: kata masuk per kata/huruf dengan stagger,
  kata kunci diskala/warna berbeda, keluar lebih cepat dari masuk.

### Implementasi di stack kita
- **ffmpeg**: ekspresi waktu di crop/overlay/drawtext/volume dengan fungsi
  easing ditulis manual, mis. easeOutBack:
  `1+2.70158*pow(t-1,3)+1.70158*pow(t-1,2)` untuk t 0..1 (overshoot).
  xfade untuk transisi (fade, wipe, circleopen, slide). zoompan hati-hati
  jitter; lebih baik crop+scale dengan ekspresi halus pada sumber besar.
- **HyperFrames/GSAP**: timeline keyframe penuh, easing bawaan, stagger,
  motion path; render headless Chromium. Ini graph editor kita yang paling
  dekat ke After Effects untuk grafis.
- **Blender**: Graph Editor asli, Rigify/BlenRig, Wiggle Bones (bake dulu),
  cloth, Geometry Nodes, VSE + compositor, tracking kamera/mask.
- **MoviePy**: komposisi Python untuk overlay bergerak sederhana.

### QC kurva
Tonton klip pada kecepatan nyata, lalu periksa frame berurutan di sekitar
keyframe: jarak antarframe harus membesar saat akselerasi dan mengecil saat
deselerasi. Jarak sama rata pada gerak peristiwa = linear robotik = cacat.
Cek juga: tidak ada sentakan di awal/akhir gerak, overshoot tidak berlebihan,
anchor tidak membuat elemen berputar aneh, teks tetap terbaca saat bergerak.

## Peta tools terinstall (2026-12-25)

- **ffmpeg/ffprobe 9.1** sistem: potong, xfade, crop/overlay keyframe
  ekspresi, lut3d/haldclut/curves, scopes (waveform/vectorscope/histogram),
  vidstab stabilisasi, chromakey, sidechaincompress, loudnorm, blackdetect/
  freezedetect/silencedetect, ass/subtitles karaoke.
- **editing-pro-venv** (Python 3.11): OpenTimelineIO 0.18.1 (timeline
  interchange OTIO/EDL/XML), PySceneDetect 0.7.4 (deteksi shot),
  auto-editor 31.13.0 (potong diam/filler), MoviePy 2.2.1, polysync 0.3.0
  (sinkron multicam via korelasi envelope audio), scipy, opencv, Pillow.
- **faster-whisper 1.2.1** (whisper-venv): transkrip + timing kata CPU.
- **Rhubarb Lip Sync 1.14.0**: viseme dari audio untuk lip-sync.
- **SoX + Rubber Band**: tempo/pitch audio tanpa artefak kasar.
- **Blender 5.3**: VSE, compositor, Graph Editor, tracking, ACES, Rigify,
  Wiggle Bones, cloth.
- **HyperFrames + GSAP**: motion graphics/title/kinetic type keyframe.
- Skill global editing (79) di ~/.agents/skills: master-editor,
  cut-point-finder, match-cut-finder, beat-snap-reeditor, grade-critic,
  film-lab, audio-mixing, captions-subtitles, platform-export, video-qa, dll.
  Catatan: video-editing-venv lama rusak (Python 3.12 sistem); pakai
  editing-pro-venv.

## Bolong yang disadari

Graph editor GUI (kurva digambar mouse) tidak ada; kurva ditulis sebagai
ekspresi/kode lalu dinilai dari klip. Roto tangan presisi per frame lambat
tanpa GUI; tracking otomatis Blender membantu tapi hasil harus dicek.
Multicam: sinkron terbukti via polysync, pemilihan angle otomatis masih
heuristik. Color grading panel seperti DaVinci (node, qualifier, power
window tracking) tidak setara; scopes + LUT + curves menutup kebutuhan
vertikal sosial. Rasa/story judgment tidak datang dari install: dibangun
dari QC klip nyata dan feedback pengguna tiap proyek.

## GPU — khusus pekerjaan berat (aturan pengguna, 2026-12-25)

pengguna: "Sekarang di bagian editing dan animasi tambahkan gpu" — "Tetapi
itu khusus yang berat" — "Jika kuota GPU masih ada". Larangan AI
video/image generation TIDAK dicabut; GPU hanya akselerasi render/
editing/simulasi pekerjaan sendiri. Kartu/upgrade berbayar tetap
dilarang. CPU-only Perang Badar adalah aturan proyek itu, bukan umum.

- Ringan tetap CPU (lokal/InstaBox/ModelScope CPU/Kaggle CPU): potong/
  gabung, subtitle, title/keyframe 2D, kartun 2D, HyperFrames, preview,
  uji gerak 3–5 detik, transkrip pendek. Tes kecil bukan pekerjaan
  berat — jangan start GPU untuk uji coba.
- GPU hanya bila salah satu ambang berat terlewati: Cycles final 720p+
  sampel banyak/denoise atau estimasi CPU > ±1 jam per scene/klip;
  Eevee/crowd besar; simulasi cloth/fluid/smoke/hair resolusi produksi;
  render 1080p/4K final; encode/scale/denoise/tracking/roto batch
  panjang; transkripsi batch besar faster-whisper CUDA.
- Sebelum GPU: cek kuota tersisa, estimasi GPU-jam (benchmark 1 frame
  di lane × jumlah frame + margin 25%), laporkan ke pengguna, GPU terkecil
  yang cukup, sisakan cadangan kuota, render per chunk. Kuota habis/
  rendah → berhenti, kembali CPU/tunda; jangan kartu/akun farming.
- Lane: Kaggle T4 16GB dulu untuk berat rutin (30 GPU-jam/minggu,
  terbarui mingguan; dicek live 2026-12-25 sisa 27,20 jam, refresh
  2026-12-26 07:00 WIB). ModelScope A10 24GB disimpan untuk VRAM 24GB/
  sesi panjang (kuota total 36 jam, terakhir terlihat 35j33m tersisa
  2026-12-24, belum dicek ulang). Colab free cadangan saja, kuota tidak
  pasti. Cek kuota Kaggle tanpa start kernel: API `GET /kernels/quota`
  lewat connector custom.kaggle.
- Paket siap pakai: `~/workspace/your_files/gpu-editing-animasi/`
  (README aturan+checklist, blender_gpu_render.py OptiX/CUDA fallback
  CPU jujur, cek_nvenc.py, verifikasi_lane_gpu.py dijalankan sekali di
  awal pekerjaan berat pertama, template kernel Kaggle + runner
  ModelScope, requirements-kaggle.txt + requirements-modelscope.txt).
  CUDA/PyTorch CUDA tidak diinstall di VM lokal tanpa GPU; statusnya
  manifest siap pasang di lane GPU.
- Skill GPU terinstall: blender-rendering + blender-simulation
  (el4cteo/blender-skills, MIT, v2.1.2). Kandidat lain, yang ditolak,
  dan yang menunggu izin (RIFE, Real-ESRGAN, background removal AI,
  MediaPipe, AI generation) tercatat di README paket GPU. Jangan
  install/pakai yang menunggu izin tanpa kata eksplisit pengguna.
