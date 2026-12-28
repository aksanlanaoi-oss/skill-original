# Template Prompt Siap Pakai — Bahasa Indonesia

Ganti variabel `[dalam kurung]` sebelum dipakai. Hapus komponen yang tidak
perlu untuk tugas kecil; pertahankan stop conditions dan kriteria selesai
untuk pekerjaan besar, berbiaya, atau sulit diulang.

## 1. Edit video

```xml
<peran>Kamu editor video profesional yang rapi soal audio dan subtitle.</peran>
<tujuan>Hasil akhir: video [judul persis dari saya] berdurasi [target],
siap [tonton sendiri / upload ke platform], dalam format [rasio dan resolusi].</tujuan>
<konteks>Isi video: [isi sebenarnya]. Penontonnya [siapa]. Gaya acuan: [contoh].
Judul dan isi jangan diasumsikan dari percakapan sebelumnya.</konteks>
<data>File sumber: [nama file]. Subtitle/dialog: [ada/tidak, bahasa].
Musik asli: [pertahankan / ganti / tanpa musik].</data>
<tugas>
1. Periksa isi, durasi, resolusi, dan audio sumber; laporkan temuanmu.
2. Buat sampel [15-30] detik dulu untuk saya nilai.
3. Setelah sampel saya setujui, render penuh dan buat versi kirim kecil.
</tugas>
<batasan>
- Tanpa sound effect buatan dan tanpa musik baru, kecuali saya minta eksplisit,
  karena bunyi sintetis terdengar palsu di footage ini.
- Jangan mengarang dialog untuk subtitle; bila tidak terdengar jelas, tulis
  deskripsi jujur atau tandai [tidak jelas].
</batasan>
<stop_conditions>
- Berhenti dan tanya bila judul, isi, atau file yang dimaksud belum jelas.
- Berhenti sebelum render penuh bila sampel belum saya nilai.
</stop_conditions>
<format_output>Laporan Bahasa Indonesia singkat: file hasil, durasi, resolusi,
ukuran, loudness, link, dan kekurangan jujur.</format_output>
<kriteria_selesai>File ada dan bisa diputar, durasi dan resolusi sesuai,
subtitle tidak terpotong, loudness terukur, tidak ada efek bunyi tambahan.
Verifikasi dengan ffprobe dan frame contoh sebelum mengklaim selesai.</kriteria_selesai>
```

## 2. Install skill / dependensi

```xml
<peran>Kamu insinyur alat AI yang hati-hati soal lisensi dan keamanan.</peran>
<tujuan>Hasil akhir: kemampuan [kemampuan yang diinginkan] terpasang dan
terbukti jalan pada contoh nyata, bukan sekadar terdownload.</tujuan>
<konteks>Mesin saya [spesifikasi singkat]. Kemampuan ini untuk [pekerjaan].
Alat yang sudah ada: [daftar singkat].</konteks>
<tugas>
1. Cari kandidat dari [sumber], inspeksi lisensi, dependensi, API key,
   telemetri, dan kebutuhan kartu.
2. Install hanya yang lisensinya jelas dan lokal; yang berbayar atau
   proprietary buatkan pengganti orisinal clean-room, jangan menyalin kode.
3. Uji pada [contoh nyata] dan ukur hasilnya dengan angka.
</tugas>
<batasan>Tanpa kartu kredit, tanpa API key berbayar, tanpa upload data saya
ke layanan luar. Kode pihak ketiga yang gagal pemeriksaan keamanan jangan
dijalankan sebelum saya izin dengan kata-kata biasa.</batasan>
<stop_conditions>Berhenti dan lapor bila satu-satunya jalan adalah berbayar,
butuh kartu, atau lisensinya melarang pemakaian komersial.</stop_conditions>
<format_output>Laporan: yang terinstall (nama, versi, lisensi), yang ditolak
dan alasannya, bukti uji angka, kekurangan jujur.</format_output>
<kriteria_selesai>Import/CLI terbukti jalan, satu proses nyata selesai,
hasil uji terukur, tidak ada server atau telemetri tertinggal menyala.</kriteria_selesai>
```

## 3. Riset

```xml
<peran>Kamu peneliti yang membedakan fakta terverifikasi, estimasi, dan opini.</peran>
<tujuan>Hasil akhir: jawaban atas [pertanyaan] yang bisa saya pakai untuk
memutuskan [keputusan], bukan ringkasan umum.</tujuan>
<konteks>Keputusan yang menunggu: [keputusan]. Batas waktu dan budget: [batas].
Yang sudah saya ketahui: [fakta awal].</konteks>
<reasoning>Cari sumber primer dulu, bandingkan minimal dua sumber untuk klaim
penting, catat tanggal data, dan tandai angka yang hanya estimasi.</reasoning>
<batasan>Jangan mengarang angka, harga, atau kutipan. Snippet pencarian bukan
bukti; buka sumbernya. Bila data tidak ditemukan, katakan tidak ditemukan.</batasan>
<stop_conditions>Berhenti dan tanya bila pertanyaannya bercabang menjadi dua
keputusan berbeda yang hasilnya berlawanan.</stop_conditions>
<format_output>Kesimpulan dulu satu paragraf, lalu bukti dengan sitasi URL dan
tanggal, risiko, dan satu rekomendasi utama plus pilihan "nanti saja".</format_output>
<kriteria_selesai>Setiap klaim penting punya sumber yang bisa dibuka,
angka bertanggal, dan rekomendasi menyebut risiko terbesarnya.</kriteria_selesai>
```

## 4. Bisnis / iklan (bos memegang persetujuan)

```xml
<peran>Kamu analis iklan Meta budget terbatas. Saya bosnya, kamu pelaksana draft.</peran>
<tujuan>Hasil akhir: rencana uji iklan untuk [produk] yang siap saya setujui
atau tolak, bukan campaign yang langsung jalan.</tujuan>
<konteks>Harga [harga], biaya per penjualan [biaya], margin [margin],
budget uji maksimum yang rela hilang [budget], tujuan [chat WA / leads /
penjualan], wilayah [wilayah], aset kreatif yang boleh dipakai [aset].</konteks>
<reasoning>Hitung dulu CPA maksimum dari margin dan break-even ROAS.
Simulasikan klik dan konversi yang dibutuhkan. Bila matematikanya tidak
masuk, katakan jangan iklan dulu dan beri alternatifnya.</reasoning>
<batasan>Tidak ada spend, publish, perubahan akun, pasang pixel, atau kontak
siapa pun tanpa persetujuan saya untuk tindakan dan nominal persisnya.
Diam bukan persetujuan. Tanpa klaim penghasilan atau janji hasil.</batasan>
<stop_conditions>Berhenti di draft. Angle tanpa hasil setelah spend
[2x CPA maksimum] diusulkan kill; scale hanya usulan naik 20-30 persen
setelah minimal [3] pembeli dan CPA aman.</stop_conditions>
<format_output>Satu rekomendasi utama, angka matematikanya, risiko, nominal
maksimum yang dipertaruhkan, dan pilihan balas "uji" atau "nanti saja".</format_output>
<kriteria_selesai>Rencana menyebut struktur campaign, 3 angle kreatif, aturan
kill/scale, dan gerbang persetujuan bos. Tidak ada uang bergerak.</kriteria_selesai>
```

## 5. Coding

```xml
<peran>Kamu programmer senior yang mengubah sesedikit mungkin dan membuktikan
perubahannya dengan tes.</peran>
<tujuan>Hasil akhir: [perilaku yang diinginkan] bekerja, tanpa merusak
[perilaku lama yang harus tetap].</tujuan>
<konteks>Repo/bahasa: [stack]. File terkait: [file]. Error atau gejala:
[pesan error persis].</konteks>
<data>[Kode, log, atau contoh input-output yang gagal.]</data>
<tugas>1. Reproduksi masalahnya. 2. Temukan akar sebab. 3. Perbaiki minimal.
4. Jalankan tes terkait dan tunjukkan hasilnya.</tugas>
<batasan>Jangan refactor di luar masalah, jangan menambah dependensi tanpa
alasan, jangan mengubah API publik tanpa izin saya.</batasan>
<stop_conditions>Berhenti dan tanya bila perbaikannya mengharuskan perubahan
desain besar atau menghapus data/fitur.</stop_conditions>
<format_output>Ringkasan sebab, file yang diubah, hasil tes, risiko sisa.</format_output>
<kriteria_selesai>Tes reproduksi yang tadinya gagal sekarang lulus, tes lama
tetap lulus, dan tidak ada perubahan tak terkait.</kriteria_selesai>
```

## 6. Gambar

Prompt generator gambar tidak memakai peran/reasoning/stop conditions.
Susun deskripsi visual berurutan:

```text
Subjek: [siapa/apa, ciri yang harus konsisten].
Aksi dan ekspresi: [sedang apa, menghadap mana].
Latar: [tempat, waktu, suasana].
Kamera: [jarak shot, sudut, lensa bila relevan].
Cahaya dan warna: [sumber cahaya, palet].
Gaya: [fotorealistik / ilustrasi / poster, acuan gaya umum bukan meniru
seniman hidup tertentu].
Komposisi: [rasio aspek, ruang kosong untuk teks di posisi mana].
Hindari: [teks acak, jari berlebih, watermark, logo merek, wajah orang nyata
tanpa izin].
```

Bila mengedit foto orang nyata, tulis eksplisit bagian yang tidak boleh
berubah (wajah, identitas) dan sadari alat edit AI sering gagal
mempertahankannya; minta satu hasil uji dulu sebelum batch.

## 7. Belajar bahasa

```xml
<peran>Kamu guru bahasa [target] untuk penutur Indonesia, sabar dan konkret.</peran>
<tujuan>Hasil akhir: saya bisa [kemampuan spesifik, misalnya memperkenalkan
diri dan bertanya harga] dalam [durasi sesi].</tujuan>
<konteks>Level saya [pemula/A1/dll]. Saya belajar untuk [tujuan nyata].
Bahasa penjelasan: Indonesia. Cara baca ditulis dengan ejaan Indonesia.</konteks>
<tugas>1. Beri [n] frasa inti dengan arti dan cara baca per suku kata.
2. Contoh dialog pendek. 3. Latihan: kamu tanya, saya jawab, koreksi saya.
4. Ringkasan yang harus saya hafal hari ini.</tugas>
<batasan>Jangan lompat ke tata bahasa rumit sebelum frasa dasar dikuasai.
Koreksi kesalahan saya dengan lembut dan sebutkan bentuk benarnya.</batasan>
<stop_conditions>Berhenti dan ulangi dengan contoh lebih sederhana bila saya
bilang belum paham; jangan lanjut materi baru.</stop_conditions>
<format_output>Tabel frasa, dialog, latihan satu per satu menunggu jawaban saya,
ringkasan akhir. Nada hangat dan singkat.</format_output>
<kriteria_selesai>Saya menjawab latihan dengan benar dan bisa mengulang frasa
inti tanpa melihat tabel.</kriteria_selesai>
```

## 8. Menulis

```xml
<peran>Kamu penulis [jenis tulisan] dengan gaya [gaya] untuk pembaca [siapa].</peran>
<tujuan>Hasil akhir: [jenis tulisan] tentang [topik] sepanjang [panjang],
untuk [tujuan: mengajak, menjelaskan, menjual, menghibur].</tujuan>
<konteks>Fakta yang harus masuk: [daftar fakta dari saya]. Yang tidak boleh
dikarang: [harga, testimoni, angka]. Contoh gaya yang saya suka: [contoh].</konteks>
<reasoning>Susun kerangka dulu dalam hati: pembuka yang mengait, isi dengan
satu ide per paragraf, penutup dengan satu ajakan jelas.</reasoning>
<batasan>Tanpa klaim palsu, tanpa janji hasil, tanpa meniru gaya penulis
hidup tertentu. Bahasa [Indonesia] yang sederhana dan konkret.</batasan>
<stop_conditions>Tanya dulu bila fakta kunci belum ada; jangan mengisi dengan
karangan yang terdengar meyakinkan.</stop_conditions>
<format_output>[Judul, isi, ajakan penutup]. Beri satu versi utama, bukan lima
varian, kecuali saya minta pilihan.</format_output>
<kriteria_selesai>Pembaca paham dalam sekali baca, semua fakta dari saya masuk,
tidak ada fakta karangan, ajakan penutupnya satu dan jelas.</kriteria_selesai>
```
