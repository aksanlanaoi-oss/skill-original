---
name: auto-skill-finder
description: "Otomatis mencari dan menginstall kemampuan yang dibutuhkan sebelum mengerjakan perintah pengguna. Pakai setiap kali tugas apa pun (bikin video, edit, animasi, dokumen, aplikasi, riset, otomasi, dll.) membutuhkan skill/tool yang belum terinstall atau belum terbukti bisa: cek skill terinstall dulu, lalu find-skills/skills.sh, lalu cari repo GitHub gratis, nilai lisensi dan biaya, baca README dan script install sebelum menjalankan, install lengkap dengan dependensi, uji jalan nyata, baru kerjakan perintahnya, lalu laporkan yang diinstall beserta lisensi dan hasil uji."
---

# Auto Skill Finder — Cari & Install Skill Otomatis

Prinsip: pengguna memberi perintah, bukan daftar tool. Bila kemampuan untuk
menjalankannya belum ada, agent yang mencarikan dan memasangnya sendiri,
tanpa menyuruh pengguna mencari, tanpa berhenti hanya karena tool belum ada.

## Pemicu

Jalankan alur ini otomatis setiap kali:

- Perintah apa pun (video, gambar, dokumen, aplikasi, data, otomasi, dll.)
  membutuhkan kemampuan yang belum terinstall, atau skill yang ada belum
  terbukti bisa mengerjakannya.
- Skill/tool yang ada gagal, kurang fitur, atau hasilnya jelek dan penyebabnya
  keterbatasan tool.
- Pengguna menyebut nama tool/repo/skill tertentu untuk dipakai.

Tidak perlu alur ini bila skill terinstall sudah terbukti cukup: langsung
kerjakan, jangan install yang tidak dibutuhkan.

## Alur wajib (berurutan)

1. **Bedah kebutuhan.** Tulis dalam satu kalimat kemampuan persis yang
   dibutuhkan perintah ini (mis. "render animasi teks kinetik vertikal",
   bukan sekadar "bikin video"). Pecah jadi sub-kemampuan bila perlu.
2. **Cek skill terinstall.** Cari di katalog skill lokal (folder skills agent
   dan skill bawaan) dengan pencarian skill. Bila ada yang cocok, baca
   `SKILL.md`-nya dan pakai. Selesai, tidak usah install apa pun.
3. **Find-skills / skills.sh.** Bila belum ada, cari di ekosistem skill
   terbuka (find-skills, skills.sh) dengan beberapa kata kunci berbeda.
   Catat kandidat: nama, sumber, jumlah install, audit keamanan bila ada.
4. **Cari GitHub.** Bila skills.sh kosong/kurang, cari repo GitHub gratis
   untuk kemampuan itu. Utamakan repo resmi pembuatnya, aktif dirawat,
   dokumentasi jelas. Ambil 2–3 kandidat untuk dibandingkan, jangan
   langsung ambil hasil pertama.
5. **Nilai lisensi & biaya** tiap kandidat sebelum menyentuh kode:
   - Boleh: MIT, Apache-2.0, BSD, ISC, CC0, Unlicense, MPL-2.0, LGPL/GPL
     (catat kewajiban copyleft bila hasil akan disebar), lisensi bebas lain
     yang jelas tertulis.
   - Lewati dan cari alternatif: tanpa file lisensi, lisensi nonkomersial
     (CC BY-NC dsb.) untuk kerja yang mungkin menghasilkan uang, berbayar,
     butuh API key, butuh kartu kredit/verifikasi kartu, trial yang meminta
     kartu, atau syarat yang melarang penggunaan yang diminta.
   - Pakai `scripts/nilai_repo.py` untuk menilai metadata kandidat secara
     konsisten dan mencatat alasannya.
6. **Baca sebelum menjalankan.** Baca README, LICENSE, dan setiap script
   install/postinstall/setup kandidat terpilih. Periksa: unduhan dari mana,
   menulis ke folder apa, mengubah konfigurasi sistem/agent atau tidak,
   telemetri, jaringan keluar, meminta kredensial atau tidak. Script yang
   tidak bisa dijelaskan isinya tidak dijalankan.
7. **Install lengkap dengan dependensi.** Pasang versi penuh yang dibutuhkan
   beserta semua dependensinya (bukan versi dikurangi), di folder lokal
   khusus (`open-source-apps/<nama>/` atau venv lokal), tanpa
   mengubah konfigurasi sistem/agent kecuali memang itu tujuannya dan
   pengguna memintanya. Skill format agent dipasang ke folder skills agent.
8. **Uji jalan nyata.** Buktikan bekerja: jalankan contoh terkecil yang
   relevan dengan perintah pengguna (render contoh, konversi contoh,
   perintah CLI, import) dan periksa keluarannya. "Terinstall" tanpa uji
   bukan selesai. Bila uji gagal, perbaiki atau ganti kandidat berikutnya.
9. **Kerjakan perintah pengguna** memakai kemampuan yang baru terpasang,
   sampai hasil akhir terverifikasi seperti biasa.
10. **Laporkan** singkat: yang diinstall, dari repo mana, lisensinya, hasil
    ujinya, dan kandidat yang dilewati beserta alasannya. Jangan laporkan
    daftar panjang yang tidak relevan dengan perintahnya.

## Aturan keras

- **Tanpa API key jangan install.** Tool/skill yang mewajibkan API key tidak
  dipasang, kecuali pengguna secara eksplisit memerintahkan pengecualian
  untuk tool itu. Key opsional: pasang tanpa key, fitur berkey dimatikan,
  dan sebutkan itu di laporan.
- **Tanpa kartu.** Langkah yang meminta kartu kredit/debit, verifikasi
  kartu, atau pembayaran adalah titik berhenti: lewati kandidat itu, cari
  alternatif gratis.
- **Kode pihak ketiga dibaca dulu.** Tidak menjalankan install script,
  postinstall, atau binary unduhan yang belum dibaca/diperiksa isinya.
- **Jangan menyalin kode berbayar.** Tool berbayar/berlisensi tertutup hanya
  dipelajari dari dokumentasi publiknya; bila dibutuhkan, buat pengganti
  orisinal (clean-room), jangan menyalin kode, aset, atau teksnya.
- **Install bukan izin lain.** Memasang tool bukan izin untuk login,
  membuat akun, memesan, membeli, menghubungi orang, atau mempublikasikan
  apa pun. Semua itu butuh perintah pengguna tersendiri.
- **Berhenti di gerbang manusia.** Login, kontrak, pembayaran, KTP/identitas,
  dan persetujuan syarat berbayar adalah langkah pengguna sendiri: berhenti
  di situ, jelaskan yang dibutuhkan, jangan mengarang data.
- **Kredensial tidak lewat chat.** Jangan meminta atau menerima password,
  kode OTP, API key, atau data pembayaran di chat; gunakan jalur aman resmi
  bila pengguna memilih melanjutkan.
- **Jangan mengarang kemampuan.** Klaim fitur repo diverifikasi dari
  README/dokumentasi dan uji nyata, bukan dari judul atau video promosi.
- **Satu kebutuhan, secukupnya.** Pasang yang dibutuhkan perintah ini saja;
  jangan memasang seluruh katalog "sekalian" tanpa diminta.
- **Hasil milik pengguna tetap miliknya.** Lisensi tool tidak mengubah
  kepemilikan hasil kerja pengguna, kecuali lisensi menyatakan sebaliknya —
  bila begitu, sebutkan sebelum memakai.

## Contoh alur: "Bikin video animasi teks"

1. Kebutuhan: animasi teks kinetik vertikal + render MP4.
2. Cek skill terinstall: ada skill animasi? Bila cukup, pakai.
3. Belum cukup → find-skills "kinetic typography", "motion graphics".
4. Kandidat GitHub dibandingkan; yang berlisensi MIT/Apache dan tanpa
   API key dipilih; yang butuh key/berbayar dilewati dengan alasan.
5. README + script install dibaca, lalu install lengkap + dependensi lokal.
6. Uji render klip contoh 3 detik, periksa frame dan audionya.
7. Buat video yang diminta, verifikasi durasi/resolusi, kirim.
8. Laporan: tool terpasang, repo, lisensi, hasil uji, yang dilewati.

## Script pendukung

- `scripts/nilai_repo.py` — menilai kandidat repo dari metadata JSON
  (lisensi, API key, kartu, berbayar, aktivitas) → putusan
  `pasang` / `lewati` / `perlu-cek` beserta alasan. Stdlib saja.
- `scripts/rencana_install.py` — menyusun rencana install tertulis dari
  kandidat terpilih (langkah, folder tujuan, perintah uji) sebelum
  eksekusi, agar install tidak improvisasi. Stdlib saja.

Detail penilaian dan templat laporan ada di
`references/penilaian-dan-laporan.md`.
