# Kandidat GitHub — evaluasi 2026-12-26

| Kandidat | Lisensi kode/model | Beban | Keputusan |
|---|---|---|---|
| FFmpeg delogo/removelogo | FFmpeg (LGPL/GPL build) | CPU, sudah ada | Dipakai, metode utama ringan |
| OpenCV inpaint Telea/NS | Apache-2.0 | CPU, sudah ada di editing-pro-venv | Dipakai, inpaint + EMA temporal |
| ProPainter (sczhou/ProPainter) | NTU S-Lab License 1.0, non-komersial saja | PyTorch + RAFT, GPU disarankan | Ditolak untuk produksi pengguna; penulisnya sendiri menghapus demo watermark-removal untuk mencegah penyalahgunaan |
| E2FGVI (MCG-NKU/E2FGVI) | CC BY-NC 4.0, non-komersial | PyTorch, GPU | Ditolak untuk produksi |
| LaMa (advimman/lama) | Apache-2.0, bobot big-lama Apache-2.0 | PyTorch, model ~200 MB, per gambar | Kandidat masa depan; belum dipasang: RAM bebas mesin kecil, per frame tanpa konsistensi temporal bisa flicker |
| IOPaint (Sanster/IOPaint) | Apache-2.0, repo terarsip 2025 | PyTorch + model unduhan, web UI | Belum dipasang; alasan sama seperti LaMa, ditambah tidak dirawat |

Catatan: lisensi model dan lisensi data latih bisa berbeda; sebelum memakai
model AI untuk video yang menghasilkan uang, periksa keduanya. Jalur yang
terpasang sekarang clean-room: skrip sendiri di atas FFmpeg/OpenCV, tanpa
menyalin kode repo mana pun, tanpa API key/akun/telemetri.

Sumber: github.com/sczhou/ProPainter, github.com/MCG-NKU/E2FGVI,
github.com/advimman/lama, github.com/Sanster/IOPaint (diakses 2026-12-26).
