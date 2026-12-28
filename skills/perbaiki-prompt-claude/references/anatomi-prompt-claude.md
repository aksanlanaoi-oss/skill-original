# Anatomi Prompt Claude — ringkasan dan sumber

Dokumen ini ringkasan dengan kata sendiri, bukan salinan dokumentasi.
Tanggal akses semua sumber: **25 Desember 2026**.

## Sumber resmi Anthropic

- Prompting best practices (referensi utama teknik di bawah):
  https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Repo resmi skill Anthropic, folder skill-creator (Apache-2.0, ada
  LICENSE.txt di foldernya; repo secara keseluruhan tidak berlisensi tunggal):
  https://github.com/anthropics/skills/tree/main/skills/skill-creator
  Commit yang diinspeksi read-only: 719bc4d (22 Desember 2026).
  Struktur aslinya: `SKILL.md` (frontmatter name + description), `scripts/`
  (termasuk `quick_validate.py` untuk validasi frontmatter), `references/`,
  `agents/`, `assets/`, `eval-viewer/`. Skill perbaiki-prompt-claude
  mengikuti pola struktur umum itu (SKILL.md + references + scripts) dengan
  isi orisinal; tidak ada teks atau kode skill-creator yang disalin.
  Pola kerja skill-creator yang diadopsi: tulis draft, uji pada prompt
  nyata, nilai hasilnya, perbaiki, ulangi.

## Referensi kreator (bukan dokumentasi resmi)

- Reel Facebook karya **Hisyam Muhammad Syah**:
  https://facebook.com/reel/3067060173625280/
  Caption-nya menawarkan cara gratis membuat alat di Gemini yang mengubah
  prompt singkat menjadi master prompt mengikuti anatomi enam bagian:
  **Role, Task, Context, Reasoning, Stop conditions, Output**, dengan prompt
  pembangunnya disematkan di komentar. Inti komentar tersemat itu, diringkas
  dengan kata sendiri: minta dibuatkan web app pembangun prompt sesuai
  struktur pada gambar; pengguna mengisi prompt singkat, AI menganalisisnya,
  lalu menghasilkan master prompt mengikuti struktur tersebut.
- Delapan langkah persisnya tidak terlihat dari caption, jadi tidak ditulis
  di sini dan tidak dikarang. Yang diambil hanya anatomi enam bagiannya dan
  ide generatornya, lalu dipetakan ke anatomi lengkap skill ini.
- Bedakan sumbernya: enam bagian di atas adalah metode kreator tersebut;
  teknik di bagian berikut berasal dari dokumentasi resmi Anthropic.

## Pemetaan enam bagian ke anatomi lengkap

| Enam bagian (reel) | Anatomi lengkap | Catatan |
|---|---|---|
| Role | Peran | Satu kalimat peran + keahlian |
| Task | Tujuan + Tugas langkah | Hasil akhir terpisah dari langkah |
| Context | Konteks + Data/input | Latar terpisah dari bahan mentah |
| Reasoning | Reasoning | Cara menganalisis sebelum menjawab |
| Stop conditions | Batasan + Kapan berhenti/tanya | Termasuk gerbang persetujuan dan batas biaya/iterasi |
| Output | Format output + Contoh + Kriteria selesai | Bentuk jawaban plus ukuran selesai |

Komponen tambahan anatomi lengkap yang tidak punya padanan langsung di enam
bagian: gaya/bahasa (masuk Output), contoh (masuk Output/Context), dan
verifikasi mandiri (masuk Reasoning/Stop conditions).

## Teknik dari dokumentasi resmi, diringkas

1. **Jelas dan langsung.** Claude digambarkan seperti karyawan baru yang
   pintar tetapi tidak tahu norma dan alur kerja kita. Uji praktisnya:
   tunjukkan prompt ke rekan yang minim konteks; bila ia bingung, Claude
   juga akan bingung. Sebutkan format output dan batasan secara spesifik,
   dan pakai daftar bernomor bila urutan langkah penting. Bila ingin Claude
   melampaui tugas pokoknya, minta eksplisit, jangan berharap ia menebak
   dari prompt kabur.
2. **Beri konteks dan alasan.** Aturan yang disertai motivasi lebih mudah
   digeneralisasi model daripada larangan telanjang. Pola: "jawaban ini
   akan dibacakan mesin, jadi jangan pakai elipsis" mengalahkan "JANGAN
   pakai elipsis".
3. **Contoh (few-shot/multishot).** Contoh adalah cara paling andal
   mengarahkan format, nada, dan struktur. Buat contoh relevan dengan kasus
   nyata, beragam termasuk kasus pinggir, dan bungkus dalam tag `<example>`
   atau `<examples>` agar tidak tercampur instruksi. Dokumentasi menyarankan
   sekitar 3–5 contoh untuk hasil terbaik pada tugas yang memang butuh.
4. **Tag XML.** Tag membantu Claude memisahkan instruksi, konteks, contoh,
   dan input variabel tanpa salah tafsir. Pakai nama tag deskriptif dan
   konsisten, sarangkan hanya bila ada hierarki alami. Tag juga bisa jadi
   penanda format output.
5. **Peran.** Menetapkan peran di system prompt memfokuskan perilaku dan
   nada; satu kalimat pun berpengaruh. Untuk prompt sekali pakai, peran di
   awal prompt tetap membantu.
6. **Konteks panjang.** Dokumen/data panjang ditaruh di atas, pertanyaan dan
   instruksi spesifik di bawahnya. Banyak dokumen dibungkus tag dokumen
   beserta sumbernya. Untuk tugas dokumen, minta Claude mengutip bagian
   relevan dulu sebelum mengerjakan tugasnya, agar jawabannya berpijak pada
   bahan, bukan ingatan.
7. **Kontrol format output.** Sebutkan bentuk yang diinginkan secara
   positif, bukan hanya larangan. Gaya prompt ikut memengaruhi gaya jawaban.
   Untuk format ketat, beri panduan eksplisit; untuk data terstruktur,
   skema JSON membuat syaratnya tegas.
8. **Prefilling sudah tidak relevan untuk model baru.** Mulai keluarga
   Claude 4.6, prefilled response pada giliran asisten terakhir tidak lagi
   didukung dan mengembalikan error. Gantinya: instruksi format eksplisit,
   tag XML penanda output, atau structured output. Jangan ajarkan prefill
   sebagai teknik utama.
9. **Reasoning dan self-check.** Model terkini punya adaptive thinking;
   prompt bisa mengarahkan kapan berpikir lebih dalam dan meminta refleksi
   atas hasil tool sebelum langkah berikutnya. Instruksi verifikasi mandiri
   ("sebelum selesai, periksa jawabanmu terhadap kriteria ini") membantu
   terutama coding dan matematika, tetapi pada sebagian model terbaru
   instruksi verifikasi berlebihan bisa membuang token; sesuaikan dengan
   model dan tugasnya. Bila thinking mati, chain-of-thought eksplisit dengan
   jawaban akhir terpisah adalah cadangan lama.
10. **Tool use eksplisit.** Model terkini mengikuti instruksi secara
    harfiah: "bisakah kamu menyarankan perubahan" menghasilkan saran,
    "ubah fungsi ini" menghasilkan tindakan. Prompt yang baik membedakan
    mode saran, mode kerjakan, dan mode berhenti-minta-izin. Panggilan tool
    independen bisa diminta paralel; yang bergantung hasil sebelumnya harus
    berurutan, tanpa placeholder tebakan.
11. **Variabel dan prompt chaining.** Bagian prompt yang berubah tiap
    pemakaian ditulis sebagai variabel jelas, misalnya `[ISI: judul]` atau
    `{{judul}}`, supaya template bisa dipakai ulang. Tugas besar dipecah
    menjadi rantai prompt: hasil tahap satu menjadi input tahap berikutnya,
    dengan titik periksa manusia di antara tahap yang berisiko.
12. **System prompt vs prompt tugas.** Aturan yang berlaku selalu (peran,
    bahasa, larangan tetap, gerbang persetujuan) tempatnya di system
    prompt/custom instruction. Hal yang berubah tiap pekerjaan (bahan,
    tujuan hari ini, format laporan) tempatnya di prompt tugas. Mencampur
    keduanya membuat prompt tugas membengkak dan aturan tetap mudah hilang.

## Anatomi dalam analogi pesanan kerja

- **Role** = jabatan karyawan yang menerima pesanan.
- **Task** = pekerjaan dan hasil akhirnya.
- **Context** = latar perusahaan, pelanggan, dan bahan di meja.
- **Reasoning** = cara karyawan memeriksa sebelum menyimpulkan.
- **Stop conditions** = kapan ia harus berhenti dan menelepon bos, batas
  lembur dan biaya yang tidak boleh dilewati.
- **Output** = bentuk laporan yang bos terima dan ukuran "beres".

Prompt yang jelek biasanya hanya berisi Task satu kalimat. Karyawan pintar
tetap harus menebak lima bagian lainnya, dan tebakannya sering bukan yang
bos maksud.
