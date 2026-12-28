# Akurasi v2 — pengetatan 2026-12-26

pengguna menilai hasil masih kurang akurat. Pengetatan ini lahir dari kegagalan
nyata kasus Jl. Kayu Mas Selatan I: dua nama apartemen satu kompleks
dihitung dua jangkar, sekolah berkonflik 1,2 km tetap dipakai, jam kantor
pemasaran berisiko dibaca jam ramai, dan pesaing aplikasi tidak dihitung.

## Verifikasi silang wajib

- Tiap tempat kunci dicek minimal dua jalur bila tersedia: local-search,
  places details dengan place_id, browser search, Google Maps di browser.
- Catat place_id, nama kanonis, alamat, koordinat, kategori, jam buka,
  rating + jumlah ulasan, tingkat harga, status tutup permanen.
- Tutup permanen dikeluarkan. Duplikat/satu kompleks digabung dan dihitung
  satu jangkar. Konflik nama/koordinat/jam ditandai, keyakinan turun,
  tidak dipilih diam-diam. Script: `scripts/verifikasi_silang.py`.

## Jarak

- Bedakan jarak garis lurus haversine dan jarak tempuh jalan. Tanpa data
  rute tool, tulis garis lurus saja, jangan klaim waktu tempuh.
- Catchment cincin 0-250, 250-500, 500-1000 m dengan hitungan pesaing
  per cincin.

## Bukti permintaan

- Rating hanya bermakna dengan jumlah ulasan; sampel <30 bukan kepastian.
- Tema ulasan hanya dari quote tool. Jam ramai hanya dari popular
  times/jam buka relevan atau label inferensi. Ukuran jangkar memakai
  proksi terbaca dan dilabeli proksi.
- Skor bukti permintaan 5 wajib >=2 sinyal independen. Inferensi jangkar
  saja maksimal 3.

## Skor dan keyakinan

- Tiap kriteria disertai keyakinan tinggi/sedang/rendah dan alasan.
- Data hilang mengurangi skor: keyakinan rendah -1, sedang tanpa sinyal
  independen -0,5. Script: `scripts/keyakinan.py`.
- Rekomendasi utama wajib keyakinan minimal sedang pada bukti permintaan
  dan celah pesaing. Kalau tidak: status belum cukup bukti, rekomendasikan
  cek lapangan termurah, bukan ide.

## Harga lokal

- Cari harga pesaing nyata sekitar titik dari tool/sumber publik.
- Tidak tersedia: estimasi katalog rentang lebar + sensitivitas impas
  harga rendah/tengah/tinggi, semua berlabel sumber/estimasi.

## Pemeriksa

`scripts/cek_akurasi_v2.py` menolak rating tanpa jumlah ulasan, jam ramai
tanpa sumber, jarak/waktu tempuh tanpa data rute, skor 5 tanpa dua sinyal,
rekomendasi tanpa keyakinan minimal.

## Cek lapangan

Laporan wajib memuat daftar cek lapangan spesifik titik 30 menit: jam,
yang dihitung, yang difoto, yang ditanyakan, tanpa mengganggu. Ini
menaikkan keyakinan, bukan pengganti analisis.
