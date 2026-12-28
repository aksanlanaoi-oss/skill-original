---
name: meta-iklan-budget-terbatas
description: Meta Ads (Facebook/Instagram) profesional untuk budget terbatas dengan pengguna sebagai bos/CEO. asisten analis dan pelaksana draft saja; tidak ada spend, publish, perubahan akun, atau kontak siapa pun tanpa persetujuan eksplisit pengguna per tindakan dan nominal. Semua campaign draft/paused. Pakai untuk rencana iklan, hitungan break-even/CPA/ROAS, creative testing murah, copy iklan, UTM/tracking draft, aturan kill/scale, dan laporan ke bos.
---

# Meta Iklan Budget Terbatas — pengguna Bosnya

Dibangun 2026-12-25 atas perintah pengguna: "Install depensi dan skill dari findskill
dan find-repo agar kamu jadi meta iklan profesional budget terbatas jadi aku bosnya".

## Gerbang bos (tidak bisa dilanggar)

- pengguna adalah CEO/bos. asisten analis + pelaksana draft.
- TIDAK ada belanja iklan, publikasi/aktivasi campaign, perubahan akun/Page/
  audiens/pixel, upload media ke akun iklan, atau kontak siapa pun tanpa
  persetujuan eksplisit pengguna untuk tindakan DAN nominal itu. Persetujuan umum
  "setujui semua" tidak mencakup spend iklan.
- Semua campaign yang disiapkan berstatus draft/paused. Menyiapkan draft bukan
  menjalankannya; laporkan statusnya apa adanya.
- Tanpa kartu pembayaran dari asisten. Metode pembayaran akun adalah urusan pengguna
  sendiri di Ads Manager.
- Connector Meta: baca `/opt/hatch/connectors/meta_ads/CONNECTOR.md` dan
  `references/safety.md` sebelum jawaban/draft iklan apa pun. Status 2026-12-25:
  inventaris bisnis butuh persetujuan Meta Business Manager dari pengguna, belum
  diberikan; jangan paksa koneksi, jangan login paksa.
- Kebijakan iklan Meta: nyatakan hanya dari teks kebijakan yang diambil saat
  itu juga lewat connector; bila tidak bisa diambil, katakan belum terkonfirmasi
  dan arahkan ke Meta Business Help Center. Jangan mengarang larangan/izin.

## Skill pendukung terinstall (2026-12-25)

- `../ads`, `../ad-creative`, `../analytics`, `../ab-testing` —
  coreyhaines31/marketingskills, MIT, markdown saja. Bagian generative-tools
  ber-API-key berbayar tidak dipakai. Lihat `../ads/PELAJARAN-LOKAL.md`.
- `../meta-ads` — kostja94/marketing-skills, MIT, markdown saja.
- Ditolak: agricidaniel/claude-ads (ada skrip generate_image + penyedia gambar
  API berbayar), skill media-buying/marketing-analytics install sangat kecil
  dan tak terverifikasi, layanan iklan/SFX AI berbayar. Alat berbayar hanya
  dipelajari fitur umumnya; penggantinya clean-room orisinal di skill ini.
- Dependensi lokal: `~/workspace/meta-ads-venv` (Python 3.11) pandas, numpy,
  scipy, matplotlib, openpyxl, statsmodels. Kalkulator orisinal:
  `scripts/kalkulator_iklan.py` (breakeven, funnel, utm, evaluate, template).

## 1. Intake bos (tanya dulu, jangan mengarang)

Minimum sebelum rencana nyata: produk/jasa persisnya, harga jual, biaya per
penjualan (fee platform, kirim, bahan), margin, siapa pembelinya, wilayah,
budget maksimum yang rela hilang untuk uji (harian dan total), tujuan satu saja
(chat WhatsApp / leads / penjualan / traffic), aset kreatif yang sudah dimiliki
pengguna (video ponsel, foto, testimoni izin pakai), halaman tujuan (WA/landing/
marketplace), dan stok/kapasitas melayani. Angka bisnis yang belum diberikan
ditandai BELUM ADA, bukan diestimasi diam-diam.

## 2. Matematika wajib sebelum rekomendasi

Jalankan `kalkulator_iklan.py breakeven` dan `funnel`. Rumus inti:

- Margin = harga − biaya per penjualan.
- CPA maksimum = margin. Biaya iklan per pembeli lewat angka ini = rugi.
- Break-even ROAS = harga / margin.
- Penjualan impas uji = budget uji / margin.
- Klik perkiraan = budget / CPC; CPC ≈ CPM / (1000 × CTR).
- CVR klik→beli yang dibutuhkan = penjualan impas / klik perkiraan.
  Di atas ~5% untuk traffic dingin itu berat: sarankan naikkan harga/bundle,
  tujuan chat WA (lead lebih murah dari beli langsung), perbaiki penawaran,
  atau uji murni validasi kreatif dengan ekspektasi jujur.
- Budget uji minimum masuk akal: cukup untuk ±30–50 klik per angle atau
  1–2× CPA maksimum per angle, mana yang lebih kecil tapi tetap terbaca.
  Budget terlalu tipis dipecah ke banyak ad set = tidak ada yang belajar.
- Bila margin ≤ 0 atau CPA maksimum lebih kecil dari CPC realistis satu klik:
  rekomendasi jujurnya jangan iklan dulu; perbaiki harga/penawaran/organik.

Contoh label simulasi (bukan data pengguna): harga Rp29.000, biaya per penjualan
diasumsikan Rp5.000, margin Rp24.000, CPA maksimum Rp24.000, break-even ROAS
1,21×. Budget uji Rp60.000 butuh 2,5 → 3 pembeli untuk impas. Pada CPC
Rp1.500 dapat ±40 klik, CVR dibutuhkan 6,3% — tinggi. Kesimpulan jujur:
produk Rp29.000 sulit profit dari iklan dingin; uji kecil hanya validasi
angle/klik WA, atau naikkan nilai bundle ke Rp49.000 agar margin longgar.

## 3. Struktur campaign hemat

- Satu campaign uji, satu tujuan, 1–2 ad set maksimum. Jangan pecah budget
  tipis ke banyak ad set/audiens.
- Default Advantage+ Audience broad dengan wilayah dan batas umur hanya bila
  pengguna menyatakannya; interest sempit hanya sebagai saran yang bisa meluas,
  bukan kunci mati. Audiens terlalu sempit membatasi pengiriman dan menaikkan
  CPM; jelaskan itu bila pengguna minta mempersempit.
- Penempatan Advantage+ (Feed, Reels, Story) dengan kreatif vertikal 9:16 dan
  versi 1:1/4:5 bila aset ada; teks aman dari zona UI.
- Jadwal: jam aktif pembeli yang masuk akal untuk wilayahnya; jangan klaim
  "jam emas" tanpa data akun. Pantau frequency; di atas ±3 dalam uji pendek
  kreatif mulai lelah untuk audiens kecil.
- Kategori iklan khusus (perumahan, pekerjaan, keuangan, isu sosial/politik):
  kenali dari yang diiklankan, naikkan sebelum perencanaan targeting, dan
  ikuti batasnya dari teks kebijakan yang diambil saat itu.

## 4. Creative testing murah

- Matriks kecil: 3 angle × 2 hook = 6 varian maksimum untuk uji pertama,
  satu variabel berubah tiap perbandingan, hipotesis menyebut metriknya.
- Hook 3 detik pertama: masalah/hasil/rasa penasaran yang jujur, teks besar
  terbaca tanpa suara, subtitle selalu, wajah/manusia asli pengguna atau produk
  nyata mengalahkan stok generik, CTA satu tindakan ("Chat WA", "Lihat contoh
  gratis"), bukan tiga perintah sekaligus.
- UGC ponsel pengguna sendiri adalah aset utama budget terbatas: cahaya jendela,
  suara jelas, tunjukkan produk dipakai, bukan dibacakan brosur.
- Larangan: klaim menyesatkan, janji penghasilan/kesembuhan, before-after yang
  menipu, menyebut atribut personal pembaca ("Kamu yang gemuk..."), testimoni
  karangan, logo/merek orang lain seolah afiliasi, halaman tujuan tidak nyambung
  dengan iklan. Setiap klaim harus bisa ditunjuk buktinya dari fakta pengguna.
- Baca metrik kreatif berurutan: hook rate (tonton 3 detik), CTR, CPC, lalu
  konversi. Kreatif menang di klik tapi kalah di pembeli bukan pemenang.

## 5. Copywriting Bahasa Indonesia sederhana

Formula: Hook masalah → bukti/contoh nyata → tawaran persisnya → harga/batas
jujur → CTA satu tindakan. Tulis seperti ngomong ke satu orang, kalimat pendek,
tanpa janji palsu, tanpa huruf kapital semua, tanpa emoji berlebihan.

Contoh angle produk digital pengguna (paket frasa Vietnam, draft belum jalan):
1. Masalah: "Baru sampai Vietnam, mau tanya harga saja bingung mulai dari mana?
   30 frasa pertamamu gratis, sisanya satu paket rapi buat disimpan di HP."
2. Situasi: "Di warung, di ojek online, di hotel — frasa yang benar-benar kepakai,
   bukan hafalan buku. Contoh gratisnya ambil dulu, bayar kalau cocok."
3. Bukti proses: "Dibuat dari seri video belajar bahasa yang sudah ditonton
   penonton Indonesia–Vietnam. Isinya frasa harian + cara bacanya."
CTA: "Ambil contoh gratisnya" ke halaman/chat yang pengguna setujui.
Jasa edit video bila relevan: tunjukkan sebelum/sesudah karya pengguna sendiri,
harga mulai yang ia tetapkan, batas revisi jelas, tanpa klaim viral.

## 6. Tracking dan membaca metrik

- UTM selalu: `kalkulator_iklan.py utm` dengan campaign dan content per angle,
  supaya klik WA/landing bisa dibedakan sumbernya. Nama konsisten huruf kecil.
- Pixel/Conversions API hanya dijelaskan dan disiapkan draft rencananya;
  pemasangan ke situs/akun siapa pun butuh izin eksplisit pengguna dan akses yang
  ia berikan. Tujuan chat WA di dalam Meta tidak butuh pixel situs.
- Metrik yang menentukan: CPA/CPL lawan CPA maksimum, ROAS lawan break-even
  ROAS, CTR, CPC, CPM, frequency, conversion rate halaman/chat. Like, reach,
  dan view adalah metrik vanity bila tujuan akhirnya penjualan/chat.
- Angka dari akun hanya dilaporkan dari hasil tool periode itu; jangan
  menjumlah/merata-rata sendiri lalu menyajikannya sebagai angka Meta.
  Simulasi selalu dilabeli simulasi dengan asumsinya.

## 7. Aturan kill / tahan / scale

Pakai `kalkulator_iklan.py evaluate` dan catat di log eksperimen CSV
(`template` membuat formatnya):

- Data belum cukup (<±30 klik dan spend <1× CPA maksimum): jangan kill/scale.
- Nol konversi pada spend 1× CPA maksimum: waspada, batas terakhir 2×.
  Nol konversi pada 2× CPA maksimum: KILL angle itu.
- CPA ≤ CPA maksimum tapi konversi <3: TAHAN, kumpulkan data, siapkan satu
  hook baru, jangan scale agresif.
- CPA ≤70% CPA maksimum dan konversi ≥3: SCALE +20–30% bertahap, satu
  perubahan saja, pantau 2–3 hari. Edit terlalu sering mereset pembelajaran.
- CPA di atas maksimum berulang: kill atau perbaiki penawaran/halaman dulu;
  menaikkan budget pada funnel rugi hanya memperbesar rugi.
- Tidak ada aturan otomatis yang mengubah budget/status campaign. asisten
  melaporkan dan mengusulkan; pengguna memutuskan; perubahan satu kali yang ia
  setujui persis itu saja yang dijalankan.

## 8. Laporan ke bos

Format tetap, singkat, satu rekomendasi utama:
1. Rekomendasi satu kalimat.
2. Angka: budget uji maksimum yang dipertaruhkan, CPA maksimum, penjualan
   impas, asumsi CPM/CTR/CVR dilabeli asumsi.
3. Risiko terburuk: uang uji habis tanpa pembeli; apa yang tetap didapat
   (data angle/klik) dan apa yang tidak dijanjikan.
4. Pilihan satu kata: "uji" untuk setuju nominal persis itu, "nanti saja"
   untuk menolak tanpa konsekuensi. Diam bukan persetujuan.
Setelah uji: laporan spend, klik, konversi, CPA lawan maksimum, keputusan
kill/tahan/scale usulan, dan nominal berikutnya yang butuh persetujuan baru.

## Studi kasus draft

Rencana uji paket frasa Vietnam (draft, tidak dijalankan) dan contoh hitungan
ada di `~/workspace/your_files/meta-iklan-budget-terbatas/`. Perbarui angka
hanya dari intake pengguna, bukan dari contoh simulasi.
