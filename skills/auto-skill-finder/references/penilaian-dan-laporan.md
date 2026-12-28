# Penilaian kandidat & templat laporan

## Urutan sumber

1. Skill terinstall lokal (paling cepat, sudah teruji).
2. find-skills / skills.sh (skill siap pakai untuk agent).
3. Repo GitHub resmi pembuat tool/library.
4. Fork/mirror hanya bila repo resmi mati dan lisensinya jelas; sebutkan
   bahwa itu fork dan siapa pengelolanya.

## Tanda bahaya saat membaca repo

- Script install mengunduh binary dari domain asing tanpa checksum.
- Meminta mematikan antivirus/keamanan, menjalankan sebagai root tanpa alasan.
- Telemetri/analytics yang tidak bisa dimatikan, terutama mengirim isi file.
- Meminta token/password di luar jalur resmi layanannya.
- Lisensi di README berbeda dengan file LICENSE (file LICENSE yang berlaku).
- Janji "gratis" tapi fitur inti terkunci langganan/API key berbayar.

## Templat laporan ke pengguna

```
Kemampuan yang dibutuhkan: <satu kalimat>
Terpasang: <nama> dari <repo> (lisensi <lisensi>), uji: <hasil uji nyata>
Dilewati: <kandidat> — <alasan: tanpa lisensi/API key wajib/berbayar/dll.>
Hasil perintahmu: <hasil akhir terverifikasi>
```

Laporan cukup satu blok singkat; detail teknis hanya bila diminta atau bila
ada batas penting (fitur berkey mati, copyleft, kualitas uji terbatas).
