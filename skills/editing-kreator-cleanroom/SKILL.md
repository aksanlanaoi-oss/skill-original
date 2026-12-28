---
name: editing-kreator-cleanroom
description: Pengganti clean-room orisinal untuk alat editing kreator berbayar/berat — deteksi kontak konsensus pose+optical flow, stabilisasi terukur vidstab, stem-lite HPSS untuk ducking musik, onset klik presisi, alignment subtitle VAD, noise reduction terukur, safe-zone vertikal dari pose. Semua lokal CPU, tanpa API key, tanpa menyalin kode/aset alat berbayar atau nonkomersial.
---

# Editing Kreator Clean-Room

Skill orisinal asisten untuk pengguna (2026-12-25), dibuat atas instruksi:
"Jika ada yang berbayar atau apa kamu pelajari kodenya terus buat pakai
skillcreator" — diterapkan dengan batas lisensi: yang dipelajari hanya
dokumentasi publik, daftar fitur, workflow, dan perilaku umum alat
berbayar/proprietary/nonkomersial. Kode sumber mereka TIDAK disalin,
tidak di-decompile, paywall/lisensi/API key tidak di-bypass, aset/teks/
model mereka tidak dipakai. Semua implementasi di sini ditulis dari nol
dari pengetahuan umum tekniknya dan kebutuhan footage pengguna.

## Alat berbayar/berat yang ditolak dan penggantinya

| Kebutuhan | Alat yang ditolak | Alasan | Pengganti orisinal di sini |
|---|---|---|---|
| Layanan SFX AI berbayar (mis. ElevenLabs SFX) | API key/berbayar | katalog SFX prosedural sendiri (skill sound-design-profesional, sintesis numpy/scipy) |
| Pemisah stem neural (Demucs MIT tapi butuh PyTorch) | torch ratusan MB–GB, RAM VM bebas ±0,5 GB saat uji | stem-lite HPSS librosa: harmonik (musik) di-duck lebih dalam dari perkusif; BUKAN stem sungguhan, jangan diklaim setara |
| Forced alignment (WhisperX BSD tapi pyannote gated + torch; stable-ts MIT tapi torch) | token gated/berat | faster-whisper word timestamp + refinement VAD energi sendiri + kamus nama |
| Denoise neural (DeepFilterNet MIT, RNNoise) | dependensi berat/model | noisereduce + pedalboard, diukur noise floor/SNR sebelum-sesudah |
| Deteksi orang YOLO (Ultralytics AGPL + torch) | lisensi AGPL + berat | MediaPipe Pose Apache-2.0 lokal, tanpa pengenalan identitas |
| Beat-sync planner API (Gemini) | API key | onset detector orisinal: highpass + spectral flux envelope 1 ms |

## Dependensi open-source terinstall (terverifikasi 2026-12-25)

Venv `~/workspace/creator-venv` (Python 3.11):
- mediapipe 0.10.21 (Apache-2.0, ±63 MB) — pose landmark CPU.
  Versi 1.5.0 Tasks GAGAL di VM ini (libEGL.so.1 tidak ada, tanpa sudo);
  0.10.21 solutions API jalan. Model pose bawaan paket, lokal.
- opencv-contrib-python 4.11.0.86 (Apache-2.0) — optical flow Farneback,
  phase correlation jitter, tracking.
- numpy 1.26.4 (BSD).
Sudah ada: ffmpeg 9.1 vidstabdetect/vidstabtransform/deshake/deflicker/
nlmeans/hqdn3d/arnndn; sound-design-venv librosa/pyloudnorm/pedalboard/
noisereduce; editing-pro-venv PySceneDetect/pysubs2/ffmpeg-normalize;
whisper-venv faster-whisper.

## Teknik dan ambang akurasi (terbukti di uji-editing-kreator)

### 1. Kontak konsensus pose + optical flow
- MediaPipe Pose per frame 30 fps: kecepatan pergelangan tangan/kaki.
  Di adegan multi-orang pose tunggal bisa berpindah orang — kecepatan
  sendi saja TIDAK cukup (uji Warrior: median selisih 200 ms dari proksi
  frame-differencing, deteksi pose 85,6% frame).
- Optical flow Farneback p99 magnitude sebagai saksi kedua.
- Aturan konsensus: pose dan flow sepakat ≤2 frame → kontak = rata-rata;
  tidak sepakat → pakai proksi frame-differencing putaran sebelumnya dan
  tandai ketidakpastian. Jangan mengklaim satu detektor sebagai kebenaran.
- SFX transient di frame konsensus; onset audio terverifikasi ≤1 frame.

### 2. Stabilisasi terukur
- vidstab dua pass; ukur jitter phase-correlation sebelum vs sesudah,
  buang frame jump-cut (jerk ≥8 px pada proxy 320×180) dari statistik.
- Warrior smoothing=12: jerk RMS 2,120 → 1,346 px (−36%).
  Maftuh smoothing=4: 1,329 → 1,114 px (−16%). Smoothing terlalu besar
  (20) justru lebih buruk — selalu ukur 2–3 nilai, pilih dari angka.
- Cek strip frame: tidak ada warp/crop berlebihan sebelum dipakai.

### 3. Stem-lite HPSS untuk ducking musik
- librosa HPSS margin 3.0: harmonik ≈ musik, perkusif ≈ transient.
- Duck harmonik depth 0,55 di sekitar kontak, perkusif 0,15.
- Uji Warrior: energi harmonik di jendela kontak turun −1,83 dB.
- Jujur: ini bukan pemisahan stem neural; dialog ikut bocor ke dua sisi.
  Untuk ducking musik di bawah SFX cukup; untuk remix vokal tidak.

### 4. Onset klik presisi (pengganti beat planner API)
- Highpass 2,5 kHz → envelope RMS hop 1 ms → spectral flux sederhana
  (selisih envelope positif). Onset = flux terbesar dalam ±300 ms dari
  perkiraan visual yang melewati ambang median lokal.
- Uji Maftuh: 6 kejadian digeser −289 s/d +299 ms (median |geser|
  ±150 ms) ke transient asli terdekat. Transient bisa suara lain
  (teriakan) — verifikasi telinga pada A/B, jangan percaya buta.

### 5. Alignment subtitle VAD (pengganti forced alignment gated)
- Timestamp kasar faster-whisper diperhalus ke onset energi pertama
  dalam ±250 ms (envelope 1 ms, ambang 4× median).
- Uji sintetis timing diketahui: error median 31 ms → 0 ms.
  Sintetis bersih bukan bukti untuk audio lapangan berisik — laporkan
  sebagai batas atas kemampuan, bukan janji.
- Kamus nama: Matoh→Maftuh, "Nama Nenyo Matoh"→"Namanya Maftuh MBG"
  (konteks pengguna, tandai belum pasti). CPS ≤20 tetap wajib.

### 6. Noise terukur
- noisereduce non-stasioner prop_decrease 0,7.
- Uji Maftuh: noise floor −44,9 → −54,3 dB, sinyal p90 −27,1 → −30,9 dB,
  SNR naik +5,7 dB. Sinyal ikut turun = jangan prop_decrease lebih
  agresif tanpa dengar A/B; suara robot adalah kegagalan.

### 7. Safe-zone vertikal dari pose
- Pusat subjek dari landmark pose; uji Maftuh deteksi 84,6% frame,
  median center-x 0,506, 81,6% frame subjek di zona tengah vertikal
  (0,28–0,72). Di bawah 80% → reframe mengikuti centroid terhaluskan,
  bukan crop tengah buta. Tanpa pengenalan identitas wajah.

## Workflow
1. Analisis dulu (scripts/analisis_kreator.py): pose, flow, jitter.
2. Bangun sampel A/B kecil (scripts/buat_v3.py), loudness disamakan
   dengan versi sebelumnya agar perbandingan adil.
3. Laporkan angka sebelum vs sesudah + yang gagal/ditolak.
4. Film penuh hanya setelah pengguna menilai sampel.

## Batas jujur
Clean-room ini tidak setara fitur berbayar: tidak ada stem neural,
tidak ada SFX generatif, pose tunggal kalah di kerumunan, alignment VAD
kalah dari forced alignment fonem. Yang dijanjikan hanya yang terukur
di laporan uji, bukan label "setara kreator" tanpa angka.
