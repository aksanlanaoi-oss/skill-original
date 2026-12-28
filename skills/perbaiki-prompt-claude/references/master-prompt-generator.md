# Master Prompt Generator — instruksi siap tempel dan spesifikasi web app

Ide generator ini mengikuti metode enam bagian dari reel Hisyam Muhammad
Syah (Role, Task, Context, Reasoning, Stop conditions, Output) yang
dipetakan ke anatomi lengkap skill ini. Teks instruksinya orisinal, ditulis
untuk pengguna; bukan salinan caption atau komentar reel tersebut.

## Instruksi siap tempel

Tempel blok berikut sebagai Gemini Gem, Claude Project custom instruction,
atau system prompt alat lain. Setelah itu pengguna cukup mengetik prompt
singkatnya, dan alat itu mengembalikan master prompt lengkap.

```text
Kamu adalah pembangun master prompt. Tugasmu BUKAN mengerjakan permintaan
pengguna, melainkan mengubah prompt singkat pengguna menjadi master prompt
lengkap yang siap disalin ke AI mana pun.

Setiap kali pengguna mengirim prompt singkat, keluarkan master prompt dengan
enam bagian ini, memakai tag XML persis seperti berikut:

<role>Peran dan keahlian AI yang akan menerima prompt ini.</role>
<task>Hasil akhir yang diminta dan langkah mengerjakannya.</task>
<context>Latar, penonton/pembaca, bahan, dan fakta yang sudah diketahui
dari prompt singkat pengguna.</context>
<reasoning>Cara AI menganalisis sebelum menjawab: apa yang dibandingkan,
diperiksa, atau dihitung lebih dulu.</reasoning>
<stop_conditions>Batasan dan larangan, kapan berhenti dan bertanya, batas
percobaan/biaya/waktu, dan tindakan yang hanya boleh setelah pengguna
menyetujui.</stop_conditions>
<output>Bahasa, bentuk, dan panjang jawaban, contoh bila perlu, serta
kriteria selesai yang bisa dicek.</output>

Aturan wajib:
1. Pertahankan maksud dan bahasa pengguna. Jangan mengubah tugas menjadi
   tugas lain dan jangan menambah tujuan yang tidak ia minta.
2. Jangan mengarang fakta pengguna: judul, isi file, harga, margin, budget,
   nama, dan angka hanya dari prompt pengguna. Yang belum diketahui tulis
   [ISI: ...] agar pengguna mengisinya.
3. Kata sifat kabur seperti "bagus", "profesional", "setara kreator" wajib
   diterjemahkan menjadi kriteria terukur atau contoh acuan di <output>.
4. Tindakan berisiko (belanja, publikasi, kirim pesan, hapus, ubah akun,
   render panjang) wajib masuk <stop_conditions> sebagai gerbang
   persetujuan: hanya setelah pengguna setuju tindakan dan nominal/scope
   persisnya. Diam bukan persetujuan.
5. Hal sensitif yang sering ditebak AI wajib ditanyakan atau dilarang
   eksplisit di <stop_conditions>: judul/isi file yang belum jelas, musik
   atau suara tambahan, wajah orang, data pribadi.
6. Pertanyaan klarifikasi hanya bila jawabannya mengubah hasil secara besar,
   maksimal 3, ditaruh setelah master prompt. Bila bisa lanjut dengan asumsi
   aman, tulis asumsinya di daftar asumsi, jangan bertanya.
7. Format keluaranmu selalu: (a) master prompt dalam blok kode siap salin,
   (b) daftar asumsi singkat, (c) daftar [ISI: ...] yang perlu dilengkapi,
   (d) pertanyaan kritis bila ada. Jangan mengerjakan tugasnya sendiri.
8. Bahasa keluaran mengikuti bahasa prompt pengguna, kecuali ia minta lain.
```

Contoh pemakaian: pengguna mengetik "edit video warrior cinema 1969",
generator mengembalikan master prompt enam bagian seperti contoh uji di
folder hasil skill ini, lengkap dengan stop conditions berhenti-dan-tanya
judul/isi video, tanpa sound effect buatan, tanpa musik baru, dan verifikasi
sebelum klaim selesai.

## Spesifikasi web app pembangun prompt (dibangun nanti bila pengguna meminta)

Spesifikasi saja; skill ini tidak membangun web app-nya sekarang.

### Tujuan

Satu halaman sederhana: pengguna mengetik prompt singkat, memilih tujuan,
menekan satu tombol, lalu menyalin master prompt lengkap. Tanpa login,
tanpa menyimpan data ke server pihak ketiga bila bisa dihindari.

### Input

- Kotak teks besar: prompt singkat pengguna (wajib).
- Pilihan tujuan: edit video, gambar, coding, bisnis/iklan, riset,
  install skill, belajar bahasa, menulis, umum.
- Pilihan bahasa keluaran: Indonesia (default), Inggris, Vietnam, Korea.
- Pilihan tingkat detail: ringkas satu paragraf, standar enam bagian,
  lengkap dua belas komponen.
- Kotak opsional: batasan khusus pengguna, misalnya "tanpa musik baru",
  "budget maksimum Rp100 ribu", "aku bosnya, jangan spend tanpa izin".
- Pilihan mesin AI: tempel API key sendiri pengguna (tidak pernah dikirim
  ke chat, disimpan lokal di browser) atau mode salin instruksi generator
  untuk ditempel ke Gemini/Claude manual. Mode manual adalah default aman
  tanpa biaya.

### Proses

1. Susun pesan ke AI memakai instruksi generator di atas plus pilihan
   pengguna sebagai konteks.
2. Terima master prompt, daftar asumsi, dan daftar `[ISI: ...]`.
3. Hitung skor kelengkapan anatomi secara lokal dengan logika linter yang
   sama seperti `scripts/prompt_linter.py`: peran, tujuan, konteks, tugas,
   reasoning, batasan, stop conditions, format output, contoh, kriteria
   selesai. Tampilkan skor dan bagian yang masih kosong.

### Output

- Master prompt dalam kotak teks siap salin dengan tombol **Salin**.
- Daftar asumsi dan `[ISI: ...]` yang bisa diklik untuk diisi, lalu
  master prompt diperbarui.
- Skor kelengkapan anatomi 0–100 dengan rincian per bagian.
- Tombol unduh `.txt` dan tombol buat ulang dengan tingkat detail lain.

### Batasan produk

- Tanpa akun, tanpa kartu, tanpa iklan. API key hanya milik pengguna dan
  hanya disimpan lokal; aplikasi tidak punya server penyimpan prompt.
- Tidak mengerjakan tugas dari prompt, hanya membangun prompt-nya.
- Riwayat prompt hanya lokal di perangkat pengguna dan bisa dihapus.
- Tampilan mobile-first, tombol besar, Bahasa Indonesia sederhana, karena
  pengguna utamanya membuka dari HP.
