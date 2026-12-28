# Dependensi skill cari-ide-bisnis-lokasi

Prinsip: stdlib dulu, tanpa API key berbayar, tanpa kartu kredit.
Data lokasi utama dari Google Maps (link pemilik) dan connector
Places/local-search. Keputusan pemilik 2026-12-26: OpenStreetMap
DIIZINKAN sebagai sumber pelengkap (membalik larangan sebelumnya):
detail jalan, kelas jalan, landuse, persimpangan, POI terpetakan
lewat geopy + Nominatim reverse dan Overpass, satu query terpadu per
titik+radius, User-Agent jelas, cache, atribusi
"© OpenStreetMap contributors". Setiap data dilabeli sumbernya;
konflik Google vs OSM ditandai dan menurunkan keyakinan.

| Dependensi | Versi | Lisensi | Dipakai untuk |
|---|---|---|---|
| Python 3 | 3.11.18 meta-ads-venv | PSF | script Python stdlib |
| Node.js | v24.11.0 lokal | MIT | script JavaScript stdlib |
| Validator resmi Anthropic skill-creator | commit 719bc4d lokal | Apache-2.0 | validasi struktur |
| Google Maps link pemilik | - | layanan Google | nama/alamat/koordinat titik via resolver redirect |
| Connector Places/local-search | bawaan Muse | - | jangkar, pesaing, jam buka, rating |

Komponen GitHub yang diperiksa dan alasan penolakannya ada di
`references/komponen-github.md`. Tidak ada kode pihak ketiga yang
disalin; konsep umum ditulis ulang orisinal.

## Tambahan putaran GitHub 2026-12-26

| Dependensi | Versi | Lisensi | Dipakai untuk |
|---|---|---|---|
| PySastrawi (har07/PySastrawi) | 1.2.1 | MIT | stemming ulasan Bahasa Indonesia di `scripts/tema_ulasan.py`, venv `~/workspace/cari-ide-bisnis-venv` |
| DBSCAN haversine orisinal | - | tulisan asisten | `scripts/klaster_pesaing.py`, konsep dari repo MIT/Apache-2.0 tanpa menyalin kode |

Jalankan script tema ulasan dengan python venv skill agar PySastrawi
terbaca; python lain tetap jalan dengan fallback tanpa stemmer dan
melaporkannya.

## Tambahan geopy + OpenStreetMap 2026-12-26

| Dependensi | Versi | Lisensi | Dipakai untuk |
|---|---|---|---|
| geopy (geopy/geopy) | 2.5.0 | MIT | Nominatim reverse geocoding di `scripts/osm_detail.py`, venv `~/workspace/cari-ide-bisnis-venv` |
| geographiclib | 2.1 | MIT | dependensi geopy |
| Nominatim + Overpass API publik | - | data © OpenStreetMap contributors (ODbL) | reverse alamat, jalan/kelas jalan, landuse, persimpangan, POI radius; satu query terpadu, cache file |
| Leaflet | 1.9.4 CDN | BSD-2-Clause | peta `scripts/buat_peta_osm.py` + tile OpenStreetMap gratis ber-atribusi |

Kebijakan pemakaian wajar: User-Agent jelas, maksimal satu reverse
geocode dan satu query Overpass per titik+radius lalu cache, tidak
bulk download tile, tidak prefetch area besar.

## Dependensi lengkap 2026-12-26 (perintah pemilik)

Pemilik meminta dependensi lengkap, bukan hanya stdlib. Kandidat yang
sebelumnya ditolak karena raksasa kini diinstall ke venv khusus skill
`~/workspace/cari-ide-bisnis-venv` dan folder node skill
`~/.claude/skills/cari-ide-bisnis-lokasi/node/`. Tetap tanpa
API key berbayar, tanpa kartu, lisensi jelas. Ukuran venv sebelum
28 MB, sesudah 653 MB. Folder node 21 MB. Waktu install Python paket
utama 84 detik, geopandas 28 detik, npm 9 detik. RAM mesin 7,8 GB;
script berat dijalankan satu-satu, bukan paralel.

| Dependensi | Versi | Lisensi | Dipakai untuk |
|---|---|---|---|
| requests | 2.34.2 | Apache-2.0 | HTTP pendukung |
| pandas | 3.1.2 | BSD-3-Clause | ringkasan statistik workbook |
| numpy | 2.4.6 | BSD-3-Clause | koordinat radian DBSCAN |
| scipy | 1.17.1 | BSD-3-Clause | dependensi scikit-learn |
| scikit-learn | 1.9.1 | BSD-3-Clause | DBSCAN haversine `klaster_pesaing.py`, fallback stdlib |
| shapely | 2.2.0 | BSD-3-Clause | buffer catchment, point-in-polygon, hull |
| h3 | 4.5.1 | Apache-2.0 | grid heksagon kepadatan res 9/10 |
| matplotlib | 3.11.2 | PSF/BSD-style | grafik kepadatan cincin dan skor |
| openpyxl | 3.1.5 | MIT | workbook ide/skor/impas |
| PyYAML | 6.0.5 | MIT | baca konfigurasi YAML bila ada |
| folium | 1.0.0 | MIT | peta Leaflet/OSM dari Python |
| geopandas | 1.2.1 | BSD-3-Clause | GeoDataFrame, proyeksi UTM catchment |
| pyproj | 3.7.2 | MIT | proyeksi, dependensi geopandas |
| pyogrio | 0.13.0 | MIT | IO geospasial, dependensi geopandas |
| geopy | 2.5.0 | MIT | Nominatim reverse, sudah ada |
| PySastrawi | 1.2.1 | MIT | stemming ulasan, sudah ada |
| leaflet (npm) | 1.9.4 | BSD-2-Clause | peta lokal tertanam, tidak bergantung CDN |
| @turf/* (npm) | 7.5.1 | MIT | distance/circle/buffer/boolean-point-in-polygon/convex/area/helpers di `cek_turf.js` |

Geopandas ternyata ringan di sini: wheel pyogrio/pyproj saja, tanpa
GDAL sistem, terinstall dan terimpor. Tidak ada paket yang gagal.
Script baru: `geospasial_lengkap.py`, `laporan_visual.py`,
`cek_turf.js`. Script lama tetap jalan dengan fallback jelas bila
dependensi opsional tidak ada. Daftar pin ada di `requirements.txt`
skill dan `node/package.json`.
