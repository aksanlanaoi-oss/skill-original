# Rubrik skor ide bisnis lokasi /30

Enam kriteria, masing-masing 0-5, total /30. Skor transparan dan bisa
dihitung ulang dari `scripts/ide_core.py`. Skor bukan janji pendapatan.

| Kriteria | 5 | 3 | 0 |
|---|---|---|---|
| Cocok budget | modal maksimum katalog <= budget | modal minimum <= budget < modal maksimum | modal minimum > budget (gugur) |
| Bukti permintaan lokasi | >=2 sinyal independen (jangkar terverifikasi + ulasan/order/harga) | jangkar terverifikasi, kebutuhan masih inferensi (maks 3) | tidak ada jangkar cocok terbukti |
| Celah pesaing | 0 pesaing sejenis dalam radius | 2 pesaing | >7 pesaing |
| Kecepatan pendapatan pertama | <=3 hari | <=14 hari | >60 hari |
| Cocok aset/waktu | tempat cocok + aset cocok + waktu >=4 jam/hari | sebagian cocok | tidak ada yang cocok |
| Risiko terbalik | risiko katalog 1 | risiko 3 | risiko 5 |

## Diskualifikasi, bukan sekadar skor rendah

- Butuh kartu kredit atau utang berbunga untuk mulai.
- Izin mustahil atau memakai lahan tanpa hak.
- Grey-market, melanggar ToS platform, atau menjual akun pihak ketiga.
- Membahayakan akun Gojek/Lalamove, misalnya order luar aplikasi memakai
  akun ojol atau lokasi palsu. Jasa antar mandiri harus terpisah total.
- Modal melebihi budget tanpa tahap uji kecil yang muat budget.
- Produk tanpa izin pangan/kesehatan yang wajib untuk jenisnya.

## Membaca lokasi

- Jangkar keramaian: sekolah, kampus, stasiun, pasar, pabrik, kos,
  perkantoran, rumah sakit, tempat ibadah, terminal, perumahan padat.
- Hanya tempat yang benar-benar dikembalikan tool tempat yang boleh dinamai
  sebagai data nyata. Koordinat tidak ditebak dari nama.
- Jam ramai dari jenis jangkar adalah dugaan berlabel sampai terbukti dari
  jam buka tool atau cek lapangan pemilik.
- Cek akses motor, parkir, keamanan berhenti, sewa, retribusi, dan izin
  sebelum modal keluar. Nominal sewa tidak dikarang.
- Celah kebutuhan: jangkar ramai tetapi pesaing sejenis sedikit dalam radius,
  atau jam ramai yang belum dilayani pesaing yang ada.

## Impas

Pembeli impas per hari = (biaya tetap per bulan / 30) /
(harga rata-rata x margin kotor persen). Semua masukan estimasi berlabel.
Tampilkan aritmetikanya dan sensitivitas harga -10%, dasar, +10%.

## Uji 7 hari

Target uji terukur, modal uji terkecil, aturan lanjut/berhenti ditulis
sebelum mulai. Prediksi uji adalah target pembuktian, bukan janji hasil.


## Kalibrasi keyakinan (akurasi v2)

Tiap kriteria disertai keyakinan tinggi/sedang/rendah dan alasan. Data
hilang mengurangi skor, bukan netral: keyakinan rendah -1, sedang tanpa
sinyal independen -0,5 (`scripts/keyakinan.py`). Rekomendasi utama wajib
keyakinan minimal sedang pada bukti permintaan dan celah pesaing; kalau
tidak, status belum cukup bukti dan yang direkomendasikan cek lapangan
termurah. Satu kompleks dihitung satu jangkar. Jarak garis lurus
dibedakan dari jarak tempuh; tanpa data rute jangan klaim waktu tempuh.
Detail: `references/akurasi-v2.md`.
