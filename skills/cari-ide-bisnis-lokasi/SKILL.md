---
name: cari-ide-bisnis-lokasi
description: "Mencari dan menyaring ide bisnis modal kecil-menengah Indonesia berdasarkan budget rupiah, tempat, dan titik lokasi maps beserta radiusnya. Memakai katalog ide berlabel estimasi, skor transparan /30, hitungan impas pembeli per hari, tautan Google Maps, peta OpenStreetMap pelengkap ber-atribusi, dan tabel jarak, pembacaan perilaku konsumen berlabel tingkat bukti, verifikasi silang dua jalur, skor terkalibrasi penalti ketidakpastian, dan katalog tepat 13 peran subagent riset yang diantrekan maksimal 3 berjalan bersamaan. Gunakan saat pengguna mengirim budget dan titik maps atau bertanya usaha apa yang cocok di suatu lokasi. Riset dan rencana saja; sewa, beli stok, daftar platform, hubungi pemilik tempat, dan spend apa pun hanya sesudah persetujuan bos atas tindakan dan nominal persisnya."
---

# Cari Ide Bisnis Berdasarkan Budget, Tempat, dan Titik Maps

Skill orisinal asisten dengan pola skill-creator asli Anthropic (struktur
SKILL.md + scripts + references, draft-uji-nilai-perbaiki, validasi resmi).
Skill `business_radar` tetap ada untuk pelajaran bisnis harian; skill ini
fokus menjawab satu pertanyaan konkret: dengan budget sekian, di titik maps
ini, usaha apa yang paling masuk akal diuji duluan. Boleh merujuk pelajaran
`business_radar` tanpa menduplikasi bank pelajarannya.

Contoh konkret cara pengguna memakainya: pengguna mengirim "budget 5 juta, titik di
dekat stasiun X, gerobak, waktu 6 jam sehari". asisten membaca jangkar dan
pesaing dalam radius dari tool tempat, menyaring katalog ide yang muat
budget, memberi skor /30, menghitung impas pembeli per hari, membuat tabel jarak dan tautan Google Maps, membaca perilaku konsumen sekitar titik, lalu melaporkan satu rekomendasi utama, satu cadangan, dan
uji kecil 7 hari. pengguna menjawab "uji" atau "nanti saja".

## Input yang ditanya atau diterima

- Budget maksimal rupiah yang siap dipakai, bukan termasuk utang.
- Titik maps: nama tempat, alamat, atau koordinat lat/lng dari pengguna.
- Radius pencarian km, bawaan 1 km bila pengguna tidak menyebut.
- Jenis tempat yang dicari atau dimiliki: kios, rumah, gerobak, online,
  atau keliling motor.
- Waktu tersedia per hari dan jamnya.
- Keahlian dan aset pengguna: motor, HP, komputer, dapur, freezer, keahlian
  bahasa/video/masak/teknik, dan sejenisnya.
- Risiko yang diterima, target pendapatan per bulan, dan pantangan.

Bila titik atau budget belum ada, tanya satu yang paling menentukan lebih
dulu. Jangan mengarang lokasi, budget, sewa, atau koordinat. Template
input ada di `references/template-input.json`; contoh uji berlabel contoh
di `references/contoh-titik.json`, bukan data nyata.

## Cara membaca lokasi (Google Maps utama, OpenStreetMap pelengkap)

Keputusan pemilik 2026-12-26: OpenStreetMap DIIZINKAN sebagai sumber
data pelengkap berdampingan dengan Google Maps/tool tempat. Google Maps
tetap sumber utama nama tempat, jam buka, rating, dan ulasan. OSM
melengkapi detail jalan, kelas jalan, landuse, persimpangan, dan POI
terpetakan lewat geopy + Nominatim reverse geocoding dan Overpass API
(`scripts/osm_detail.py`). Setiap data dilabeli sumbernya Google atau
OSM; konflik antar-sumber ditandai dan menurunkan keyakinan seperti
verifikasi silang v2. Pemakaian wajar: satu query Overpass terpadu per
titik+radius, satu reverse geocode, User-Agent jelas, hasil di-cache,
atribusi "© OpenStreetMap contributors" di laporan dan peta. Yang tidak
terpetakan di OSM ditulis tidak terpetakan, bukan dianggap tidak ada.

1. Titik dari link Google Maps pemilik: jalankan
   `scripts/resolver_link_maps.py "<link>"` yang mengikuti redirect dan
   mengekstrak nama tempat, alamat, koordinat dari URL akhir
   (`!3d/!4d` diprioritaskan). Bila redirect HTTP tidak cukup, buka link
   di browser langsung dan baca URL/titik hasil akhirnya. Koordinat
   tidak pernah ditebak; bila tetap gagal, laporkan persis yang terbaca
   dan minta nama tempat.
2. Detail sekitar dari Google Maps yang terbaca di browser dan connector
   Places (`/opt/hatch/bin/local-search`, baca dokumen connector-nya)
   serta browser search: jangkar, pesaing, alamat jalan, jam buka,
   rating/jumlah ulasan, kategori, koordinat. Hanya data yang benar-benar
   dikembalikan yang boleh dinamai; jarak haversine dari koordinat
   record yang sama (`scripts/jarak.py`).
3. Detail OSM `scripts/osm_detail.py LAT LNG --radius-m 1000`: alamat
   reverse, jalan dan kelas jalan titik, jalan bernama sekitar, landuse,
   persimpangan terdekat, POI bernama dalam radius, semua berlabel OSM
   dan di-cache.
4. Analisis ruas `scripts/analisis_ruas.py`: jalan titik berada,
   karakter titik, jangkar terdekat per jenis, pesaing se-ruas vs
   radius, cincin catchment 0-250/250-500/500-1000 m, baris bukti
   nama + jarak.
5. Perilaku konsumen `scripts/perilaku_konsumen.py`: segmen dari jangkar
   nyata, jam puncak, sensitivitas harga, rating/ulasan/tema keluhan
   bila tool memberi. Setiap kesimpulan berlabel tingkat bukti: data
   tool langsung, inferensi jangkar, atau belum ada data. Jumlah ulasan
   kecil (<30) bukan kepastian; keluhan tidak dikarang. Tanpa scraping
   melanggar ToS.
6. Akurasi `scripts/cek_akurasi.py` dan spesifisitas
   `scripts/cek_spesifisitas.py`: laporan wajib menyebut sumber dan
   tanggal baca, estimasi katalog berlabel estimasi terpisah dari data
   nyata, rekomendasi wajib menyebut nama jalan titik, minimal dua
   jangkar/pesaing nyata, dan dua jarak eksplisit. Rekomendasi yang bisa
   ditempel ke lokasi mana pun ditolak.

## Mesin ide dan skor

Katalog di `references/katalog-ide.json`: kuliner gerobak, minuman, laundry
kiloan, fotokopi/ATK, tambal ban, cuci motor, jasa antar lokal, titip jual,
frozen food, agen pulsa/PPOB, servis HP, pangkas rambut, jahit permak,
sarapan pagi, kopi keliling, produk digital bahasa, jasa video UMKM, sayur
antar pagi, bengkel motor rumahan, toko sembako mini. Tiap ide ada rentang
modal awal, biaya tetap per bulan, harga rata-rata, margin kotor estimasi
berlabel, tempat cocok, jangkar cocok, jam ramai, risiko, kecepatan
pendapatan pertama, uji termurah, aset cocok, dan izin yang dicek.

Skor transparan /30, enam kriteria 0-5: cocok budget, bukti permintaan
lokasi, celah pesaing, kecepatan pendapatan pertama, cocok aset/waktu,
risiko terbalik. Rubrik lengkap `references/rubrik-skor.md`. Diskualifikasi:
butuh kartu kredit, izin mustahil, grey-market atau melanggar ToS,
membahayakan akun Gojek/Lalamove, modal melebihi budget tanpa tahap uji.
Satu rekomendasi utama plus satu cadangan, prediksi uji 7 hari sebagai
target pembuktian, dan angka impas pembeli per hari dengan aritmetika
ditunjukkan. Tidak menjanjikan pendapatan.

## Katalog tepat 13 subagent

`references/katalog-13-subagent.json` berisi tepat 13 peran: pencari titik
dan jangkar keramaian, pemeta pesaing, pembaca perilaku konsumen dan jam ramai,
penjaga budget, penggali ide, penghitung margin dan impas, pemeriksa sewa
dan izin, penilai risiko, perancang uji kecil 7 hari, pembuat peta Google Maps dan OpenStreetMap, penulis laporan bos, advokat setan, penjaga gerbang
persetujuan pemilik. Tiap peran ada tugas, input, output, pendukung, dan
kapan dipanggil.

13 adalah katalog peran siap dipanggil, bukan 13 berjalan bersamaan.
Maksimal 3 subagent berat berjalan bersamaan, sisanya antre bergiliran.
Script memvalidasi jumlah peran tepat 13 dan menunjukkan antreannya:
`python3 scripts/skor_lokasi.py --rencana`.

## Peta hasil: OpenStreetMap + tautan Google Maps

Peta tampilan boleh memakai Leaflet + tile OpenStreetMap gratis
ber-atribusi "© OpenStreetMap contributors"
(`scripts/buat_peta_osm.py`): marker biru titik, hijau jangkar, merah
pesaing, lingkaran radius. Hormati kebijakan tile OSM: pemakaian wajar
laporan pribadi, tidak bulk download/prefetch. Laporan tetap memuat
tabel jarak dan tautan Google Maps per titik/jangkar/pesaing, file HTML
tabel tautan pendamping, dan sketsa SVG titik relatif sebagai fallback
offline. Widget peta Muse boleh untuk presentasi.

## Scripts

- `scripts/ide_core.py` — inti: katalog, haversine, skor /30, impas,
  sensitivitas, saringan, rencana 13 peran. Stdlib saja.
- `scripts/saring_ide.py input.json [--json]` — saring ide per budget,
  radius, dan jenis tempat.
- `scripts/jarak.py LAT1 LNG1 LAT2 LNG2` — jarak haversine km.
- `scripts/skor_lokasi.py input.json` — jangkar/pesaing dalam radius;
  `--rencana` — tahap riset dirutekan ke 13 peran dengan antrean maks 3.
- `scripts/impas.py ID_IDE` — impas dan sensitivitas harga satu ide.
- `scripts/resolver_link_maps.py "<link>"` — resolver link Google Maps
  ke nama/alamat/koordinat dari redirect URL akhir.
- `scripts/analisis_ruas.py input.json` — karakter titik, pesaing
  se-ruas, cincin catchment, baris bukti.
- `scripts/perilaku_konsumen.py input.json` — segmen, jam puncak,
  sensitivitas harga, keluhan, label tingkat bukti.
- `scripts/cek_spesifisitas.py input.json laporan.md` — tolak
  rekomendasi umum tanpa jalan/nama nyata/jarak.
- `scripts/cek_akurasi.py input.json laporan.md` — pemeriksa lama.
- `scripts/verifikasi_silang.py input.json` — konflik antarjalur, tutup
  permanen, satu kompleks, keyakinan per tempat.
- `scripts/keyakinan.py input.json` — skor /30 terkalibrasi penalti
  ketidakpastian dan gerbang rekomendasi.
- `scripts/cek_akurasi_v2.py input.json laporan.md` — tolak rating tanpa
  jumlah ulasan, jam ramai tanpa sumber, tempuh tanpa data rute, skor 5
  tanpa dua sinyal, rekomendasi tanpa keyakinan minimal.
- `scripts/klaster_pesaing.py input.json` — DBSCAN haversine
  scikit-learn bila tersedia dengan fallback orisinal stdlib dan
  perbandingan label keduanya, kepadatan cincin per km2, tetangga
  terdekat, luas convex hull; tempat KONFLIK dikeluarkan.
- `scripts/geospasial_lengkap.py input.json` — catchment buffer
  250/500/1000 m proyeksi UTM shapely/geopandas point-in-polygon,
  luas hull area layanan, grid heksagon H3 res 9/10. Venv skill.
- `scripts/laporan_visual.py input.json folder` — grafik matplotlib
  kepadatan cincin dan skor, workbook openpyxl ide/skor/impas +
  ringkasan pandas, peta folium OSM ber-atribusi. Venv skill.
- `scripts/cek_turf.js input.json` — jarak, catchment lingkaran,
  point-in-polygon, convex hull + luas dengan Turf lokal folder
  node skill; fallback pesan jelas bila Turf tidak ada.
- `scripts/tema_ulasan.py input.json` — tema keluhan/pujian ulasan
  Bahasa Indonesia, leksikon orisinal + stemming PySastrawi (MIT,
  venv `~/workspace/cari-ide-bisnis-venv`) bila tersedia. Ulasan hanya
  dari tool/sumber sah; sampel <30 bukan kepastian.
- `scripts/osm_detail.py LAT LNG [--radius-m 1000] [--json]` — detail
  OSM pelengkap: reverse geocode Nominatim via geopy, satu query
  Overpass terpadu, cache, atribusi. Jalankan dengan venv skill
  `~/workspace/cari-ide-bisnis-venv` agar geopy terbaca.
- `scripts/buat_peta_osm.py input.json keluaran.html` — peta Leaflet
  lokal tertanam dari folder node skill (CDN hanya fallback) + tile
  OpenStreetMap gratis ber-atribusi, marker titik/jangkar/pesaing.
- `scripts/buat_laporan.py input.json folder` — laporan markdown, tabel
  tautan Google Maps HTML, sketsa SVG offline.
- `scripts/validasi_input.js input.json` — validator budget/titik/radius
  dan katalog tepat 13 peran, Node stdlib.
- `scripts/format_tabel.js` — formatter tabel ide dari JSON saringan.
- `scripts/jalankan.sh input.json folder` — satu perintah ujung-ke-ujung.

Dependensi lengkap dicatat di `references/dependensi.md` dan
`requirements.txt`: venv khusus skill `~/workspace/cari-ide-bisnis-venv`
(requests, pandas, numpy, scipy, scikit-learn, shapely, h3,
matplotlib, openpyxl, PyYAML, folium, geopandas, geopy, PySastrawi)
dan folder node skill (Leaflet lokal + modul Turf). Script lama tetap
jalan dengan fallback stdlib/pesan jelas bila dependensi opsional
tidak ada. Tanpa API key berbayar, tanpa kartu.

## Gerbang bos

Riset dan rencana saja. Sewa tempat, beli stok atau peralatan, daftar
platform, hubungi pemilik tempat, atau spend apa pun hanya sesudah pengguna
menyetujui tindakan dan nominal persisnya. Diam bukan persetujuan. Laporan
ditutup pilihan "uji" atau "nanti saja", satu rekomendasi utama, tanpa
menumpuk pertanyaan keputusan.

## Akurasi v2 (pengetatan 2026-12-26)

Baca `references/akurasi-v2.md` sebelum analisis. Inti: tempat kunci
diverifikasi silang minimal dua jalur (`scripts/verifikasi_silang.py`),
satu kompleks dihitung satu jangkar, konflik ditandai dan menurunkan
keyakinan, jarak garis lurus dibedakan dari jarak tempuh, rating wajib
dengan jumlah ulasan, bukti permintaan 5 wajib dua sinyal independen dan
inferensi jangkar maksimal 3, skor dipenalti ketidakpastian
(`scripts/keyakinan.py`), rekomendasi utama wajib keyakinan minimal
sedang pada bukti permintaan dan celah pesaing atau statusnya belum
cukup bukti, harga lokal dicari dari sumber publik, laporan memuat daftar
cek lapangan spesifik titik 30 menit, dan lolos `scripts/cek_akurasi_v2.py`.

## Batas jujur

Angka katalog adalah estimasi berlabel untuk penyaringan awal, bukan data
pasar terverifikasi dan bukan janji pendapatan. Bukti permintaan dari
jangkar adalah indikator, bukan hitungan arus orang. Sebelum modal keluar,
harga lokal, sewa, izin, dan jam ramai wajib dicek di lapangan atau dari
sumber resmi. Data contoh selalu berlabel contoh dan tidak boleh dilaporkan
sebagai lokasi nyata.
