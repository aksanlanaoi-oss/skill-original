---
name: perbaiki-prompt-claude
description: "Memperbaiki prompt mentah pengguna menjadi prompt lengkap siap salin mengikuti anatomi prompt Claude (peran, tujuan, konteks, tugas, reasoning, batasan, stop conditions, format output, contoh, kriteria selesai). Gunakan saat pengguna bilang perbaiki prompt ini, buat master prompt, prompt-ku kurang bagus, atau mengirim prompt singkat yang ambigu untuk edit video, install skill, riset, bisnis, iklan, coding, gambar, belajar bahasa, atau menulis. Mempertahankan maksud dan bahasa pengguna, menandai data yang belum ada, dan tidak mengarang fakta pengguna."
---

# Perbaiki Prompt Claude

Ubah prompt mentah pengguna yang pendek atau ambigu menjadi perintah kerja lengkap
yang tidak perlu ditebak AI. Anggap prompt seperti pesanan kerja ke karyawan
baru yang pintar tetapi belum tahu kebiasaan bosnya: sebutkan siapa dia,
hasil akhirnya apa, bahan dan batasannya apa, kapan harus berhenti dan
bertanya, dan bagaimana bos menilai pekerjaan itu selesai.

## Cara pengguna memakai skill ini

pengguna cukup mengirim prompt mentahnya lalu bilang **"perbaiki prompt ini"**.
Tidak perlu ia mengisi formulir panjang. Tugas skill ini yang melengkapi
anatominya dari konteks percakapan, dan menandai yang belum diketahui.

## Anatomi prompt

### Enam bagian inti

Metode ringkas yang juga dipakai kreator Hisyam Muhammad Syah dalam reel
Facebook-nya (lihat atribusi di `references/anatomi-prompt-claude.md`):
**Role, Task, Context, Reasoning, Stop conditions, Output**.
Skill ini memetakan enam bagian itu ke anatomi lengkap di bawah, bukan
menggantikannya.

| Enam bagian | Anatomi lengkap skill ini | Isinya |
|---|---|---|
| Role | Peran | AI berperan sebagai siapa, keahlian dan sudut pandangnya |
| Task | Tujuan + Tugas langkah | Hasil akhir yang diminta dan langkah mengerjakannya |
| Context | Konteks + Data/input | Latar, bahan, file, fakta yang sudah diketahui |
| Reasoning | Reasoning | Cara berpikir/analisis sebelum menjawab: urutan memeriksa, membandingkan, memverifikasi |
| Stop conditions | Batasan + Kapan berhenti/tanya | Larangan, gerbang persetujuan, batas iterasi/biaya/waktu, kapan berhenti dan bertanya |
| Output | Format output + Kriteria selesai | Bentuk jawaban, bahasa, panjang, dan ukuran "selesai" yang bisa dicek |

### Anatomi lengkap (12 komponen)

1. **Peran** — satu kalimat. Contoh: "Kamu editor video profesional…"
2. **Tujuan / hasil akhir** — benda hasil yang bisa dinilai, bukan aktivitas
   kabur. "Film 7 menit siap tonton", bukan "edit yang bagus".
3. **Konteks** — latar yang mengubah keputusan: siapa penontonnya, alat yang
   tersedia, kejadian sebelumnya, alasan aturan dibuat.
4. **Data / input** — file, teks, angka, tautan yang jadi bahan. Pisahkan
   bahan dari instruksi dengan tag XML agar tidak tercampur.
5. **Tugas langkah** — urutan kerja bila urutan penting; bila tidak, cukup
   tujuan dan biarkan AI memilih cara.
6. **Reasoning** — instruksi analisis sebelum menjawab. Contoh: "Sebelum
   menyimpulkan, bandingkan dulu X dengan Y, lalu periksa Z." Untuk tugas
   sederhana bagian ini boleh satu kalimat atau dihilangkan.
7. **Batasan / larangan** — yang tidak boleh dilakukan, selalu dengan
   alasannya bila ada. Larangan tanpa alasan lebih mudah dilanggar model.
8. **Stop conditions** — kapan berhenti, kapan bertanya, batas percobaan,
   biaya, atau waktu. Contoh: "Berhenti dan tanya bila judul video belum
   jelas. Maksimal 2 kali render uji sebelum lapor."
9. **Gaya / bahasa** — bahasa jawaban, nada, panjang, tingkat detail.
10. **Format output** — struktur jawaban: judul, poin, tabel, file, link.
    Sebutkan yang diinginkan, bukan hanya yang dilarang.
11. **Contoh** — 1–3 contoh hasil yang dianggap benar bila gaya/format sulit
    dijelaskan. Contoh mengalahkan penjelasan panjang.
12. **Kriteria selesai + verifikasi** — ukuran terukur dan cara membuktikannya
    sebelum mengklaim selesai: durasi, resolusi, angka, file ada, link jalan.

Tidak semua prompt butuh 12 komponen. Prompt cepat cukup: tujuan, konteks
satu kalimat, batasan terpenting, format output. Prompt pekerjaan besar,
berbiaya, atau sulit diulang wajib lengkap, terutama stop conditions dan
kriteria selesai.

## Mode perbaiki (mode utama)

1. Baca prompt mentah dan konteks percakapan. Pertahankan maksud, bahasa,
   dan kata kunci khas pengguna. Jangan mengubah tugas menjadi tugas lain.
2. Tandai yang hilang: tujuan kabur, bahan tidak disebut, batasan tidak ada,
   format tidak jelas, kriteria selesai tidak ada, gerbang persetujuan tidak
   ada.
3. Keluarkan tiga hal, urutan ini:
   - **Prompt perbaikan siap salin** dalam blok kode, struktur XML di bawah.
   - **Yang diubah dan kenapa**, maksimal 5 poin singkat.
   - **Yang masih perlu pengguna isi**, hanya bila ada `[ISI: ...]`.
4. Data yang belum diketahui jangan dikarang. Tulis `[ISI: budget maksimum]`,
   `[ISI: judul video]`, dan sebagainya.
5. Pertanyaan hanya yang mengubah hasil secara besar, maksimal 3, dan hanya
   bila prompt perbaikan tidak bisa dipakai tanpa jawaban itu. Bila bisa
   lanjut dengan asumsi aman, tulis asumsinya eksplisit di dalam prompt:
   "Asumsi: …; bila salah, koreksi sebelum mulai."
6. Jalankan linter bila tersedia untuk skor sebelum/sesudah:
   `python3 scripts/prompt_linter.py --text "..."` atau beri path file.
   Di VM pengguna, `python3` sistem stdlib-nya tidak lengkap; pakai
   `~/workspace/editing-pro-venv/bin/python scripts/prompt_linter.py ...`.
   Skor adalah alat cek kelengkapan, bukan vonis kualitas mutlak.

## Struktur XML siap pakai

```xml
<peran>Kamu adalah [peran dan keahlian].</peran>

<tujuan>
Hasil akhir: [benda hasil yang bisa dinilai].
</tujuan>

<konteks>
[Latar, penonton/pembaca, alat tersedia, kejadian sebelumnya.]
</konteks>

<data>
[Bahan: file, teks, angka, tautan. Tulis [ISI: ...] bila belum ada.]
</data>

<tugas>
1. [Langkah pertama.]
2. [Langkah berikutnya.]
</tugas>

<reasoning>
Sebelum menjawab, [cara menganalisis: bandingkan, periksa, hitung].
Tampilkan kesimpulan dan bukti pentingnya saja.
</reasoning>

<batasan>
- [Larangan + alasannya.]
- Jangan mengarang fakta yang tidak ada di <data>.
</batasan>

<stop_conditions>
- Berhenti dan tanya bila [kondisi kritis belum jelas].
- Maksimal [n] kali percobaan / [batas biaya/waktu], lalu lapor.
- [Gerbang persetujuan: tindakan yang hanya boleh setelah bos setuju.]
</stop_conditions>

<format_output>
Bahasa: [bahasa]. Bentuk: [struktur jawaban]. Panjang: [batas].
</format_output>

<contoh>
[Contoh hasil yang benar, bila gaya/format sulit dijelaskan.]
</contoh>

<kriteria_selesai>
- [Ukuran terukur 1.]
- [Ukuran terukur 2.]
- Verifikasi dulu dengan [cara cek] sebelum mengklaim selesai.
</kriteria_selesai>
```

Nama tag konsisten dan deskriptif. Tag bersarang hanya bila ada hierarki
nyata, misalnya beberapa dokumen di dalam `<data>`. Dokumen panjang ditaruh
di atas, pertanyaan/tugas spesifik di bawahnya.

## Versi ringkas satu paragraf

Untuk prompt cepat, gabungkan anatomi inti dalam satu paragraf:

> Kamu [peran]. Buatkan [hasil akhir] untuk [konteks/penonton], memakai
> bahan [data]. Ikuti batasan ini: [batasan terpenting + alasannya].
> Berhenti dan tanya bila [kondisi kritis]. Jawab dalam [bahasa] berbentuk
> [format], dan anggap selesai bila [kriteria terukur].

## Mode master prompt generator

Bila pengguna ingin alat yang otomatis mengubah prompt singkat menjadi master
prompt, berikan instruksi siap tempel di
`references/master-prompt-generator.md`. Instruksi itu bisa ditempel sebagai
Gemini Gem, Claude Project custom instruction, atau system prompt lain.
Keluarannya selalu master prompt enam bagian siap salin plus daftar asumsi
dan `[ISI: ...]`, bukan langsung mengerjakan tugasnya.

Spesifikasi web app pembangun prompt sederhana juga ada di file yang sama.
Itu spesifikasi untuk dibangun nanti bila pengguna meminta; skill ini sendiri
tidak membangun web app.

## Template siap pakai

Template Bahasa Indonesia dengan variabel `[dalam kurung]` ada di
`references/template-prompt.md`: edit video, install skill/dependensi,
riset, bisnis/iklan, coding, gambar, belajar bahasa, menulis. Pakai
template terdekat lalu sesuaikan, jangan memaksa semua komponen masuk.

## Aturan anti-ambigu

- **Jangan mengarang fakta pengguna**: judul/isi file, harga, margin, budget,
  nama produk, dan data pribadi hanya dari pengguna atau bahan yang ia beri.
  Yang belum ada menjadi `[ISI: ...]`.
- **Kata sifat bukan kriteria**: "bagus", "profesional", "setara kreator"
  harus diterjemahkan menjadi ukuran: durasi, resolusi, angka, contoh acuan,
  atau daftar cek yang bisa dinilai pengguna.
- **Tindakan vs saran dibedakan**: "buatkan/perbaiki/install" berarti
  kerjakan; "beri saran/analisis" berarti jangan mengubah apa pun dulu.
  Tulis eksplisit di prompt perbaikan.
- **Gerbang persetujuan disebut**: belanja, publikasi, kirim pesan, hapus,
  ubah akun, dan render panjang hanya setelah persetujuan untuk tindakan
  dan nominal/scope persisnya. Diam bukan persetujuan.
- **Larangan khas pengguna ditulis, bukan diingat diam-diam**: misalnya
  tanpa musik baru, tanpa sound effect buatan, tanpa kartu kredit, audio
  asli saja. Prompt yang baik berdiri sendiri tanpa ingatan percakapan.
- **Satu rekomendasi utama** bila keluarannya keputusan, plus pilihan mudah
  menolak seperti "nanti saja". Jangan menumpuk pertanyaan.
- **Verifikasi sebelum klaim selesai** selalu masuk kriteria selesai untuk
  pekerjaan berkas, install, upload, dan kirim pesan.

## Pelajaran dari kegagalan nyata (gotchas)

- Prompt "edit video ini" tanpa judul/isi membuat AI mengarang isi video.
  Perbaikannya: stop condition "berhenti dan tanya judul serta isi video
  bila belum jelas; jangan menyimpulkan dari pesan sebelumnya".
- "Ada efek-efek" tanpa batasan menghasilkan sound effect sintetis yang
  ditolak pengguna. Perbaikannya: sebutkan efek apa yang boleh, apa yang
  dilarang, dan minta sampel kecil dinilai dulu sebelum render penuh.
- "Setara kreator/profesional" tanpa ukuran menghasilkan klaim, bukan bukti.
  Perbaikannya: kriteria angka dan contoh acuan.
- "Jadi aku bosnya" harus diterjemahkan menjadi gerbang persetujuan konkret:
  siapa menyetujui apa, nominal berapa, dan apa yang terjadi bila diam.
- Musik, suara, dan wajah orang adalah wilayah sensitif: tulis eksplisit
  boleh/tidak bolehnya di prompt, jangan biarkan AI menebak.

## Beda singkat untuk AI lain

Anatomi ini paling pas untuk Claude yang kuat membaca tag XML dan instruksi
panjang terstruktur. Untuk ChatGPT/Gemini struktur yang sama umumnya tetap
membantu, tetapi tag XML bisa diganti judul markdown dan instruksi sistem
ditaruh di custom instruction/Gem bila tersedia. Untuk generator gambar/video,
prompt berisi deskripsi visual berurutan (subjek, aksi, latar, kamera,
cahaya, gaya, rasio) dan negative prompt bila alatnya mendukung; peran,
reasoning, dan stop conditions tidak dipakai. Jangan mengklaim satu format
sama persis untuk semua alat.

## Referensi

- `references/anatomi-prompt-claude.md` — ringkasan anatomi dan teknik dari
  dokumentasi resmi Anthropic plus pemetaan enam bagian reel referensi,
  dengan URL sumber dan tanggal akses.
- `references/template-prompt.md` — delapan template siap pakai.
- `references/master-prompt-generator.md` — instruksi generator siap tempel
  dan spesifikasi web app pembangun prompt.
- `scripts/prompt_linter.py` — linter kelengkapan prompt, Python stdlib saja,
  tanpa API key dan tanpa telemetri.
