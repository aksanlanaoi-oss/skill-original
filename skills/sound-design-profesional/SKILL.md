---
name: sound-design-profesional
description: Sound design dan foley film/vlog yang realistis — layering transient+body+tail, convolution reverb ruang, EQ carve dialog, kompresi/limiter, loudness LUFS/true peak, otomasi volume musik, sinkronisasi frame kontak, variasi anti-pengulangan, QC A/B. Sintesis orisinal lokal, tanpa sampel abu-abu, tanpa API key, tanpa musik baru kecuali diminta.
---

# Sound Design Profesional

Skill orisinal lokal, ditulis 2026-12-25 setelah pengguna menilai SFX prosedural
versi pertama "jelek". Pelajaran utamanya: satu lapis noise + satu sine +
dentang generik terdengar sintetis. Realisme datang dari layer, ruang,
variasi, dan penempatan yang jujur terhadap gambar.

## Aturan keras

- Tanpa kartu, tanpa API key, tanpa AI generation, tanpa paket SFX bajakan
  atau lisensi abu-abu. Sampel eksternal hanya bila lisensinya terverifikasi
  CC0 per file dan sumbernya dicatat; sintesis orisinal lebih diutamakan.
- Tanpa musik baru kecuali pengguna meminta. Musik asli hanya diatur volumenya.
- Dentang logam hanya bila senjata/perisai/benda logam benar terlihat di
  frame. Pukulan tangan/kaki anak tidak berdentang.
- Jangan mengklaim stem terpisah bila musik+dialog+SFX menyatu di satu mix.
  Bila ada audio pra-SFX (segmen kerja sebelum mix akhir), pakai itu sebagai
  basis bersih; bila tidak ada, akui SFX lama masih terdengar di bawah.
- Sampel A/B dulu, dinilai pengguna, baru render film penuh.

## Dependensi lokal (terverifikasi 2026-12-25)

Venv `~/workspace/sound-design-venv` (Python 3.11):

| Paket | Versi | Lisensi | Guna |
|---|---|---|---|
| numpy | 2.4.6 | BSD-3-Clause dkk | sintesis, mixing |
| scipy | 1.17.1 | BSD | filter SOS, convolution reverb |
| soundfile | 0.14.0 | BSD | baca/tulis WAV |
| pyloudnorm | 0.2.0 | MIT | ukur LUFS (BS.1770) |
| pedalboard | 0.9.26 | **GPLv3** | kompresor/limiter/reverb — tool lokal saja, jangan distribusikan sebagai bagian produk tertutup |
| librosa | 0.11.0 | ISC | analisis onset/RMS |
| noisereduce | 3.0.3 | MIT | reduksi noise basis bila perlu |
| pyrubberband | 0.4.0 | ISC | time-stretch/pitch (CLI Rubber Band 3.3.0 lokal, GPL, tool lokal) |

SoX 14.4.2 + Rubber Band 3.3.0 ada di `~/workspace/tools/sox-rubberband/`
(perlu `LD_LIBRARY_PATH=.../usr/lib/x86_64-linux-gnu`).

Skill eksternal yang ditemukan lewat find-skill (2026-12-25) tetapi **belum
diinstall** karena clone-nya gagal execution-risk check dan butuh konfirmasi
pengguna dengan kata-kata biasa sebelum dijalankan/diinstall:
`Leonxlnx/earshot` (MIT, katalog SFX kode CPU, tanpa API key di base install;
extra `llm` memakai API key — jangan dipakai) dan
`bianbianzhu/procedural-sfx` (MIT, sintesis numpy/scipy frame-accurate).
Kandidat berbayar/API (ElevenLabs SFX, generative-media) ditolak.

## Resep layering (inti v2)

Setiap kejadian = 3–5 lapis dengan peran berbeda:

1. **Transient** (0–30 ms): yang membuat telinga percaya ada kontak.
   Pukul: noise burst bandpass 1.2–3.5 kHz, decay sangat cepat.
   Kelereng: klik highpass >4 kHz + partial inharmonik kaca.
2. **Body** (50–250 ms): massa benda. Pukul: sine pitch-drop 150→55 Hz +
   harmonik rendah. Jatuh: 100→40 Hz. Kelereng di beton: knock ~700 Hz pelan.
3. **Tekstur** (100–500 ms): kulit/kain (noise bandpass 400–1600 Hz),
   kerikil/debu (grain noise lowpass, amplitudo acak), gelinding kelereng
   (noise bandpass 2.5–5 kHz termodulasi benjolan kecil, menurun).
4. **Ruang/tail**: convolution dengan impulse response buatan sendiri —
   noise stereo decay eksponensial, dibandpass 300 Hz–4 kHz. Luar ruang:
   IR pendek ±0.45 s, wet ±12%. Bukan hall bioskop; adegan kampung/halaman
   adalah ruang terbuka, ekornya pendek dan gelap.
5. **Whoosh ayunan**: noise bandpass yang pusatnya menyapu naik lalu turun
   mengikuti kecepatan ayunan, amplitudo swell sin², berakhir tepat sebelum
   kontak. Whoosh yang menabrak transient terdengar seperti efek kartun.

## Variasi anti-pengulangan

- Seed acak per kejadian: pitch ±8%, velocity 0.6–1.0, pan mengikuti posisi
  subjek di frame (±0.4), durasi decay ±20%, frekuensi partial digeser.
- Jangan menaruh SFX di setiap gerakan. Pilih kontak yang terbaca di frame
  (inspeksi frame berurutan), sisanya biarkan suara asli adegan bekerja.
- Sinkronisasi: transient tepat di frame kontak, whoosh selesai sebelum itu.

## Mix

- Basis (musik+dialog asli) diturunkan secukupnya saat SFX masuk
  (ducking kurva halus, attack ±30 ms, release ±250 ms, anti-pumping),
  bukan dimatikan. EQ carve: potong basis 2–5 kHz sesaat bila transient
  tertutup, pulihkan sesudahnya.
- Bus SFX: kompresor ringan (threshold −18 dB, ratio 3) lalu limiter.
- Master: loudness −16 LUFS untuk film, −14 LUFS vlog bila peak aman;
  true peak ≤ −1 dBTP (cek oversample 4×). Perbandingan A/B wajib
  loudness disamakan, kalau tidak yang lebih keras selalu terdengar "lebih bagus".
- Otomasi volume musik mengikuti cerita: turun di dialog, swell di klimaks,
  fade panjang di penutup; perubahan volume mengikuti dissolve gambar.

## QC

1. Dengarkan A/B loudness-sama; cek transient tidak menusuk, body tidak
   menggelegar, tail tidak mengaburkan dialog berikutnya.
2. Waveform: tidak clipping, tidak ada SFX yatim tanpa kontak visual.
3. Ukur LUFS + true peak tiap file, catat angkanya, jangan dikarang.
4. Kekurangan jujur ditulis: basis 480p/handheld, dialog tertutup musik,
   SFX lama yang masih menyatu bila basis bersih tidak ada.

## Resep spesifik

- **Pukul tangan/kaki**: transient kulit + slap kain + body pitch-drop +
  debu. Tanpa logam.
- **Jatuh ke tanah/rumput**: thud rendah + grain kerikil/tanah 0.4 s +
  gesekan kain; rumput lebih gelap (lowpass lebih rendah) dari beton.
- **Kerumunan/perkelahian**: sedikit pukulan pilihan + langkah/gesekan
  latar pelan; jangan dinding SFX.
- **Klik kelereng kaca**: partial inharmonik ±3.2/4.7/6.9/9.1 kHz decay
  60–120 ms + knock lantai + gelinding halus menurun. Sentilan jari lebih
  pelan dan lebih rendah dari benturan kelereng-kelereng.
- **Whoosh**: lihat layering; kecepatan ayunan menentukan lebar sapuan.

Implementasi referensi: `~/workspace/your_files/uji-sound-design/buat_ab_sfx_v2.py`
(sintesis orisinal numpy/scipy, tanpa sampel eksternal).

## Putaran kedua — stem-lite, onset, noise terukur (2026-12-25)
Lihat skill `editing-kreator-cleanroom` untuk implementasi orisinalnya.
- Stem-lite HPSS librosa margin 3.0 menggantikan pemisah stem neural
  yang terlalu berat untuk VM: duck harmonik (musik) 0,55, perkusif
  0,15 di sekitar kontak; energi harmonik jendela kontak −1,83 dB (uji
  Warrior). Bukan stem sungguhan, jangan diklaim begitu ke pengguna.
- Onset klik: highpass 2,5 kHz + flux envelope 1 ms, jendela ±300 ms;
  geseran dilaporkan, transient teriakan bisa ikut tertangkap.
- Noise: noisereduce prop 0,7 menaikkan SNR Maftuh +5,7 dB
  (floor −44,9→−54,3 dB) tapi sinyal p90 ikut −3,8 dB; lebih agresif
  wajib A/B dengar dulu, suara robot = gagal.
- Layanan SFX berbayar/API tidak dipakai; katalog prosedural orisinal
  di skill ini adalah penggantinya, tanpa menyalin kode/aset mereka.

## Pelajaran pengguna 2026-12-25 — tanpa SFX tambahan (mengikat)
pengguna menilai SFX sintetis v1/v2/v3 pada footage anak Warrior dan vlog
kelereng Maftuh: "Jelek semua", lalu memutuskan "Tanpa sound efek saja".
- Default untuk footage anak/vlog/dokumenter pengguna: audio asli saja,
  TANPA SFX tambahan (pukulan, klik, whoosh, dentang) kecuali pengguna
  meminta eksplisit untuk proyek itu.
- Akurasi timing/offset ms tidak menyelamatkan bunyi yang terdengar
  palsu; jangan menjawab penolakan bunyi dengan resep SFX baru atau
  sampel A/B lagi. Hapus trek SFX, atur volume/EQ/loudness audio asli.
- Intro tanpa whoosh: keheningan singkat + fade audio asli.
