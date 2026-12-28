# Auto Skill Finder — Cari & Install Skill Otomatis

**Beri perintahnya. Biar agent yang mencarikan kemampuannya.**

`auto-skill-finder` adalah skill untuk AI agent (format `SKILL.md`) yang
mengubah cara agent menjawab perintah yang kemampuannya belum ia punya.
Alih-alih berhenti dengan "saya tidak punya tool untuk itu" atau menyuruhmu
mencari dan menginstall sendiri, agent akan mencari kemampuan yang
dibutuhkan, menilai keamanannya, menginstall-nya, membuktikan ia bekerja,
lalu mengerjakan perintahmu sampai selesai.

Singkatnya: **kamu memberi perintah, bukan daftar tool.**

---

## Masalahnya

Agent modern sebenarnya bisa mengerjakan jauh lebih banyak daripada yang
terinstall di mesinnya. Ekosistem skill dan tool terbuka sudah besar —
skills.sh, GitHub, dan repo open-source untuk animasi, editing video,
dokumen, data, otomasi, dan banyak lagi. Tapi dalam praktiknya ada tiga
hambatan yang membuat kemampuan itu tidak pernah sampai ke tanganmu:

1. **Agent berhenti terlalu cepat.** Kemampuan belum terinstall dianggap
   sama dengan tidak bisa, padahal solusinya mungkin tinggal satu install
   gratis.
2. **Kamu yang disuruh jadi teknisi.** Mencari kandidat, membandingkan
   lisensi, membaca script install, memasang dependensi, menguji — semua
   beban itu dilempar ke pengguna, yang sebenarnya hanya ingin hasilnya.
3. **Install sembarangan itu berisiko.** Repo tanpa lisensi, tool yang
   diam-diam meminta API key atau kartu, script install yang tidak dibaca —
   menginstall tanpa menilai bisa lebih berbahaya daripada tidak
   menginstall sama sekali.

## Solusinya

Skill ini memberi agent satu alur wajib yang aman dan berurutan setiap kali
sebuah perintah membutuhkan kemampuan yang belum ada:

> cek yang sudah terinstall → cari di skills.sh → cari di GitHub →
> nilai lisensi & biaya → baca sebelum menjalankan → install lengkap →
> uji jalan nyata → kerjakan perintahnya → laporkan.

Dua prinsip yang tidak bisa ditawar di sepanjang alur itu:

- **Gratis dan legal saja.** Hanya kandidat berlisensi jelas (MIT,
  Apache-2.0, BSD, ISC, CC0, dan sejenisnya), tanpa API key wajib, tanpa
  kartu, tanpa pembayaran.
- **Terbukti, bukan diklaim.** "Terinstall" belum selesai. Kemampuan baru
  harus diuji dengan contoh nyata yang relevan sebelum dipakai mengerjakan
  perintahmu, dan hasil akhirnya tetap diverifikasi seperti biasa.

## Cara kerja langkah demi langkah

1. **Bedah kebutuhan.** Agent menuliskan kemampuan persis yang dibutuhkan
   perintah ini dalam satu kalimat — misalnya "render animasi teks kinetik
   vertikal", bukan sekadar "bikin video".
2. **Cek skill terinstall.** Bila katalog skill lokal sudah punya yang
   cocok dan terbukti bisa, agent langsung memakainya. Tidak ada install
   yang tidak dibutuhkan.
3. **Cari di find-skills / skills.sh.** Ekosistem skill terbuka dicari
   dengan beberapa kata kunci; kandidat dicatat beserta sumber, jumlah
   install, dan audit keamanannya bila ada.
4. **Cari di GitHub.** Bila skills.sh kosong atau kurang, agent mencari
   repo GitHub gratis, mengutamakan repo resmi pembuatnya yang aktif
   dirawat dan dokumentasinya jelas. Diambil 2–3 kandidat untuk
   dibandingkan — tidak langsung mengambil hasil pertama.
5. **Nilai lisensi & biaya** tiap kandidat sebelum menyentuh kode
   (detailnya di bagian aturan keamanan di bawah). Script pendukung
   `scripts/nilai_repo.py` membantu penilaian ini konsisten: putusannya
   `pasang` / `lewati` / `perlu-cek` beserta alasannya.
6. **Baca sebelum menjalankan.** README, LICENSE, dan setiap script
   install/postinstall kandidat terpilih dibaca dulu: mengunduh dari mana,
   menulis ke folder apa, mengubah konfigurasi atau tidak, ada telemetri
   atau permintaan kredensial atau tidak. Script yang tidak bisa
   dijelaskan isinya tidak dijalankan.
7. **Install lengkap dengan dependensi.** Versi penuh yang dibutuhkan,
   bukan versi yang dikurangi, dipasang di folder lokal khusus tanpa
   mengubah konfigurasi sistem/agent kecuali memang itu tujuannya dan kamu
   memintanya. `scripts/rencana_install.py` menyusun rencana install
   tertulis sebelum eksekusi, supaya tidak ada improvisasi.
8. **Uji jalan nyata.** Contoh terkecil yang relevan dijalankan dan
   keluarannya diperiksa — render contoh, konversi contoh, perintah CLI,
   import. Bila uji gagal, agent memperbaiki atau beralih ke kandidat
   berikutnya, bukan menyerahkan kegagalan itu kepadamu.
9. **Kerjakan perintahmu** memakai kemampuan yang baru terpasang, sampai
   hasil akhir terverifikasi.
10. **Laporkan singkat:** apa yang diinstall, dari repo mana, lisensinya,
    hasil ujinya, dan kandidat yang dilewati beserta alasannya.

## Contoh nyata: uji kinetic typography

Skill ini bukan teori — ia sudah diuji dengan perintah sungguhan:
**"bikin animasi teks kinetik"**, kemampuan yang saat itu belum terinstall.

Yang terjadi, mengikuti alur di atas:

- Kebutuhan dibedah: animasi teks kinetik vertikal + render MP4.
- Skill terinstall dicek: belum ada yang cocok.
- find-skills menemukan kandidat kinetic-typography; pencarian GitHub
  membandingkan tiga kandidat dengan `nilai_repo.py`.
- Kandidat berlisensi **MIT** dipilih dan diinstall sebagai skill
  `kinetic-typography`. Kandidat lain yang **tidak punya file lisensi
  dilewati** — persis seperti aturan keamanannya, bukan diambil karena
  terlihat bagus.
- Uji jalan nyata menghasilkan video contoh **10,0 detik, 1080×1920,
  30 fps, H.264 + AAC, 282 KB** dengan 6 adegan teks animasi. Jujur soal
  detailnya: contoh itu dirender dengan PIL + FFmpeg mengikuti resep
  skill-nya, bukan memakai Remotion — laporan ujinya menyebut itu apa
  adanya, tidak dibesar-besarkan.

Itulah pola yang kamu dapat setiap kali: kemampuan dicarikan, yang tidak
aman dilewati dengan alasan, dan hasilnya dibuktikan dengan file nyata —
bukan janji.

## Aturan keamanan

Aturan ini keras dan berlaku di setiap install, bukan saran:

- **Lisensi harus jelas.** Boleh: MIT, Apache-2.0, BSD, ISC, CC0,
  Unlicense, MPL-2.0, LGPL/GPL (kewajiban copyleft dicatat bila hasil
  akan disebar), dan lisensi bebas lain yang tertulis jelas. **Dilewati:**
  repo tanpa file lisensi, lisensi nonkomersial untuk kerja yang mungkin
  menghasilkan uang, dan syarat yang melarang penggunaan yang diminta.
- **Tanpa API key, jangan install.** Tool yang mewajibkan API key tidak
  dipasang, kecuali kamu secara eksplisit memerintahkan pengecualian untuk
  tool itu. Bila key hanya opsional, tool dipasang tanpa key, fitur
  berkey dimatikan, dan itu disebutkan di laporan.
- **Tanpa kartu.** Langkah yang meminta kartu kredit/debit, verifikasi
  kartu, trial berkartu, atau pembayaran adalah titik berhenti: kandidat
  itu dilewati dan dicarikan alternatif gratis.
- **Kode pihak ketiga dibaca dulu.** Tidak ada install script, postinstall,
  atau binary unduhan yang dijalankan sebelum dibaca/diperiksa isinya.
- **Tidak menyalin kode berbayar.** Tool berbayar atau berlisensi tertutup
  hanya dipelajari dari dokumentasi publiknya. Bila kemampuannya
  dibutuhkan, dibuat pengganti orisinal (clean-room) — bukan menyalin
  kode, aset, atau teksnya.
- **Install bukan izin lain.** Memasang tool bukan izin untuk login,
  membuat akun, memesan, membeli, menghubungi orang, atau mempublikasikan
  apa pun. Semua itu butuh perintahmu tersendiri.
- **Berhenti di gerbang manusia.** Login, kontrak, pembayaran,
  KTP/identitas, dan persetujuan syarat berbayar adalah langkahmu sendiri:
  agent berhenti di situ, menjelaskan yang dibutuhkan, dan tidak mengarang
  data.
- **Kredensial tidak lewat chat.** Agent tidak meminta atau menerima
  password, kode OTP, API key, atau data pembayaran di chat.
- **Tidak mengarang kemampuan.** Klaim fitur repo diverifikasi dari
  dokumentasi dan uji nyata, bukan dari judul atau video promosi.
- **Secukupnya saja.** Yang dipasang hanya yang dibutuhkan perintah ini —
  bukan seluruh katalog "sekalian" tanpa diminta.

## Cara install

Skill ini bagian dari koleksi
[skill-original](https://github.com/aksanlanaoi-oss/skill-original).
Salin foldernya ke direktori skills agent kamu:

```bash
git clone https://github.com/aksanlanaoi-oss/skill-original.git
cp -r skill-original/skills/auto-skill-finder ~/.claude/skills/
```

Untuk Muse/agent lain: salin folder `skills/auto-skill-finder/` ke
direktori skills agent tersebut. Isi foldernya:

- `SKILL.md` — instruksi alur dan aturan keras untuk agent;
- `scripts/nilai_repo.py` — menilai kandidat repo dari metadata JSON
  (lisensi, API key, kartu, berbayar, aktivitas) → `pasang` / `lewati` /
  `perlu-cek` beserta alasan. Python stdlib saja, tanpa dependensi;
- `scripts/rencana_install.py` — menyusun rencana install tertulis dari
  kandidat terpilih sebelum eksekusi. Python stdlib saja;
- `references/penilaian-dan-laporan.md` — detail penilaian dan templat
  laporan.

## Cara pakai

Tidak ada perintah khusus yang harus kamu hafal. Cukup beri perintah
seperti biasa — bikin video, edit gambar, buat dokumen, otomasi, riset —
dan bila kemampuannya belum ada, alurnya berjalan otomatis.

Kalau mau memicunya secara eksplisit, kalimat seperti ini juga bekerja:

> "Bikin video animasi teks. Kalau skill-nya belum ada, cari dan install
> yang gratis dan lisensinya jelas, uji dulu, lalu kerjakan."

Yang akan kamu terima kembali: hasil perintahmu, plus laporan singkat
berisi tool yang diinstall, repo dan lisensinya, hasil uji nyatanya, dan
kandidat yang dilewati beserta alasannya.

## Batas yang jujur

Supaya tidak salah harap:

- Skill ini **tidak membuat semua hal jadi bisa**. Bila satu-satunya
  kandidat berbayar, tanpa lisensi, atau mewajibkan API key/kartu, agent
  akan melewatinya, mencari alternatif, dan bila tidak ada, melapor apa
  adanya — bukan memaksakan install yang melanggar aturan.
- Kualitas hasil tetap bergantung pada tool yang ditemukan dan perintahmu;
  skill ini menjamin proses pencarian, penilaian, dan pengujian yang
  benar, bukan hasil yang sempurna setiap kali.
- Install tetap mengubah mesinmu (folder lokal khusus, lengkap dengan
  dependensi). Laporan akhir selalu menyebut apa yang dipasang dan dari
  mana, supaya kamu bisa memeriksanya atau menghapusnya.

## Kenapa layak dicoba

Karena hambatan terbesar memakai agent sering bukan kemampuannya, tapi
jarak antara "perintahmu" dan "tool yang belum terinstall". Skill ini
menutup jarak itu dengan cara yang aman: gratis, berlisensi jelas, dibaca
dulu, diuji nyata, dan dilaporkan terbuka.

Pasang sekali, lalu berhenti mendengar "saya tidak punya tool-nya" untuk
hal-hal yang sebenarnya tinggal dicarikan.

---

Lisensi MIT, lihat [LICENSE](../../LICENSE) di root repo. Skill original
berbahasa Indonesia, divalidasi dengan validator skill-creator resmi
("Skill is valid!").
