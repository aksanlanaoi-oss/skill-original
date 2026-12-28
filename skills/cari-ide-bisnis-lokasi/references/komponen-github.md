# Komponen GitHub yang diperiksa (2026-12-26)

Dicari dengan find-skills (`npx skills find`) dan GitHub API. Aturan:
tanpa API key berbayar/kartu, tanpa melanggar ToS Google Maps, dan
saat putaran ini OpenStreetMap dilarang pemilik; larangan itu
DIBALIK 2026-12-26, lihat Putaran 3 di bawah.

## Kandidat diperiksa, ditolak sebagai runtime

| Repo | Lisensi | Bintang | Alasan ditolak sebagai runtime |
|---|---|---:|---|
| cablate/mcp-google-map (skill google-maps) | MIT | 518 | Wajib `GOOGLE_MAPS_API_KEY` berbayar/billing kartu |
| sandbaseai/sandbase-skills (local-market-research) | Apache-2.0 | 214 | API SandBase berbayar, ada pricing per capability |
| CartoDB/agent-skills (carto-site-selection, carto-trade-area-analysis) | MIT | 8 | Butuh akun CARTO dan LDS API berbayar untuk isochrone/enrichment |
| j-naish/business-agent-skills (google-maps-research) | tidak ada lisensi | 2 | Lisensi tidak jelas, tidak boleh disalin |
| isaaccorley/geospatial-skills | Apache-2.0 | 92 | Geospatial raster/GDAL, bukan analisis titik Google Maps |

## Ide yang dipelajari dan ditulis ulang orisinal (clean-room)

Tidak ada kode/teks kandidat yang disalin. Konsep umum yang diterapkan
dengan tulisan dan script sendiri:

- Dari google-maps (cablate): utamakan koordinat dan place_id daripada
  alamat ambigu, rantai search -> details, kegagalan tool bukan data,
  atribusi sumber. Di sini: resolver link Google Maps pemilik +
  connector Places/local-search yang sudah ada, tanpa API key.
- Dari carto-trade-area-analysis: catchment bertingkat dan skor/ranking
  lokasi. Di sini: cincin jarak 0-250, 250-500, 500-1000 m di
  `scripts/analisis_ruas.py`, skor transparan /30 yang sudah ada.
- Dari carto-site-selection: tumpang-tindih/cannibalization pesaing.
  Di sini: pesaing se-ruas dan kepadatan per kategori/cincin.
- Dari local-market-research (sandbase): analisis kompetisi lokal,
  sentimen, pisahkan observasi dari interpretasi, sebut celah bukti.
  Di sini: `scripts/perilaku_konsumen.py` dengan label tingkat bukti
  dan `scripts/cek_akurasi.py`.

## Putaran 2: script/repo pendukung (2026-12-26)

Dicari lagi atas perintah pemilik untuk menambah akurasi. Data tetap
Google Maps/tool tempat; saat itu OSM dilarang, dibalik di Putaran 3.

### Diterima dan diintegrasikan

| Repo | Lisensi | Bintang | Integrasi |
|---|---|---:|---|
| har07/PySastrawi | MIT | 366 | Diinstall PySastrawi 1.2.1 ke venv khusus `~/workspace/cari-ide-bisnis-venv`; dipakai `scripts/tema_ulasan.py` untuk stemming ulasan Bahasa Indonesia. Leksikon tema keluhan/pujian ditulis orisinal asisten. |
| devMohamedA1i/cluster-dbscan | Apache-2.0 | 0 | Konsep DBSCAN haversine dipelajari, implementasi ditulis orisinal stdlib di `scripts/klaster_pesaing.py` (tanpa menyalin kode; repo kecil belum teruji komunitas). |
| iikw-qw/delivery-geo-clustering | MIT | 0 | Konsep zona padat antar dipelajari; kepadatan cincin per km2 dan tetangga terdekat ditulis orisinal di script yang sama. |

### Diperiksa, ditolak

| Repo | Lisensi | Bintang | Alasan |
|---|---|---:|---|
| Turfjs/turf | MIT | 10598 | Mesin geospasial JS besar; kebutuhan titik kecil cukup stdlib, convex hull ditulis orisinal. |
| shapely/shapely | BSD-3-Clause | 4584 | Dependensi GEOS biner; berlebihan untuk titik/cincin/hull sederhana. |
| uber/h3-py | Apache-2.0 | 1054 | Grid H3 biner besar; catchment cincin sudah cukup untuk radius 1 km. |
| scikit-learn/scikit-learn | BSD-3-Clause | 68717 | Raksasa untuk DBSCAN titik sedikit; DBSCAN stdlib orisinal cukup dan teruji. |
| geopy/geopy | MIT | 4873 | Saat itu ditolak karena OSM dilarang; DITERIMA di Putaran 3 sesudah pemilik mengizinkan OSM. |
| googlemaps/google-maps-services-python | Apache-2.0 | 4981 | Wajib API key Google Maps berbayar/billing. |
| google/open-location-code | Apache-2.0 | 4382 | Plus code hanya dicatat resolver sebagai petunjuk; decode tidak diperlukan dan tidak boleh jadi koordinat palsu. |
| fajri91/InSet | tidak ada lisensi | 163 | Leksikon sentimen Indonesia tanpa lisensi jelas; tidak disalin, leksikon tema ditulis orisinal. |
| jpawitro/twitter-sentiment-analysis-id | MIT | 7 | Notebook Twitter lama 15 MB, bukan ulasan tempat; konsep leksikon saja. |
| Parser URL Maps kecil (utkarshlcf0/atlas, unrealdinesh/gmaps-url-coords, iamutaki/google-map-extractor) | tidak ada lisensi | 0 | Tidak disalin; pola query_place_id, !1s place_id, plus code ditambah orisinal ke resolver. |
| Repo site-selection/trade-area kecil tanpa lisensi (hirorinya, Semperiem, jackson-marcus) | tidak ada lisensi | 0 | Tidak disalin; konsep catchment/saturasi sudah ada dan diperkuat script klaster. |

### Bukti uji putaran 2 pada data Kayu Mas Selatan I v2

`klaster_pesaing.py` pada input v2: cincin 0-250 m berisi 4 tempat
kepadatan 20,37/km2, cincin 250-500 m 1 tempat 1,70/km2, cincin
500-1000 m 2 tempat 0,85/km2. DBSCAN eps 250 m: satu klaster inti 5
tempat (bengkel 48 m, laundry 77 m, Gading Icon 212 m, RS Mediros
248 m, Oak Tower 310 m) dan 2 titik menyendiri (SMP Villa Mas 521 m,
Pasar Palad 614 m). SDN Pulogadung dikeluarkan karena KONFLIK.
Artinya tambahan akurasi: kepadatan usaha/jangkar terkonsentrasi di
cincin dalam, sedangkan pasar dan sekolah berada di luar klaster inti,
sehingga titip belanja Pasar Palad adalah perjalanan terpisah 614 m
garis lurus, bukan satu klaster jalan kaki yang sama.
`tema_ulasan.py` pada data Kayu Mas jujur menghasilkan 0 ulasan,
tingkat bukti belum ada data; pada contoh berlabel contoh 2 ulasan,
tema harga dan pelayanan terdeteksi dengan stemming PySastrawi.
Resolver kini juga mengekstrak query_place_id, !1s place_id, plus code.

## Putaran 3: geopy + OpenStreetMap diizinkan (2026-12-26)

Pemilik membalik larangan sebelumnya: "Install geopy dan izinkan
openstreetmaps". geopy 2.5.0 (MIT) diinstall ke venv khusus skill.
OSM kini sumber pelengkap berdampingan Google Maps: Google tetap
utama nama/jam/rating/ulasan, OSM melengkapi jalan/kelas jalan/
landuse/persimpangan/POI terpetakan via `scripts/osm_detail.py`
(geopy Nominatim reverse + satu query Overpass terpadu, cache,
atribusi © OpenStreetMap contributors). Peta Leaflet + tile OSM
gratis kembali boleh (`scripts/buat_peta_osm.py`). Data dilabeli
sumbernya; konflik antar-sumber menurunkan keyakinan.

Bukti uji Kayu Mas Selatan I ada di catatan pembaruan Drive dan
`~/workspace/your_files/cari-ide-bisnis-lokasi/osm-v4/`.
