---
name: sculta-3d
description: Modeling 3D prosedural headless dengan Sculta sebagai pengganti Blender untuk part mekanik, bracket, flange, housing, gear, mesh watertight/manifold, boolean CSG, dan ekspor GLB/STL/OBJ/STEP plus pratinjau PNG tanpa GPU. Gunakan untuk permintaan buat model 3D, part, casing, dudukan, atau mesh siap cetak/ekspor. Bukan untuk sculpting organik, rigging, animasi karakter, atau render sinematik.
compatibility: Node.js 18+ dan paket npm sculta-3d terinstall lokal di ~/workspace/open-source-apps/sculta/. Tanpa API key, tanpa kartu, tanpa GPU.
---

# Sculta 3D — Pengganti Blender Headless untuk Modeling Prosedural

Sculta adalah pilihan pertama pengganti Blender headless untuk pekerjaan 3D yang cocok. Tulis model sebagai Sculta-Pipe deklaratif, evaluasi dengan mode strict, ekspor mesh, dan buat pratinjau PNG. Jangan membuka Blender untuk pekerjaan yang bisa diselesaikan Sculta.

## Kapan memakai Sculta

- Modeling prosedural dan parametrik dari primitif: box, cyl, cone, sphere, torus, pipe, gear, revolve, extrude2d, loft, tube, thread, text3d.
- Part mekanik: bracket, flange, housing/casing, dudukan, spacer, knob, gear, baut dan ulir sederhana.
- Boolean CSG add/cut/intersect dengan hasil watertight dan manifold.
- Mesh siap cetak 3D atau siap pakai di engine lain: ekspor GLB, STL, OBJ, STEP.
- Pratinjau studio cepat 4 tampak tanpa GPU untuk dinilai sebelum lanjut.

## Batas jujur — Blender tetap dipakai untuk

Sculta bukan pengganti Blender untuk semua hal. Tetap gunakan Blender untuk:

- Sculpting organik: wajah, tubuh, makhluk, lipatan kain, detail pahatan bebas.
- Rigging dan animasi karakter: tulang, weight painting, shape key, animasi jalan/ekspresi.
- Render sinematik Cycles/EEVEE: pencahayaan realistis, material node kompleks, volumetrik, kompositing.
- Simulasi: cloth, fluid, rigid body, partikel, rambut.
- UV unwrapping detail dan texture painting untuk aset game/film.

Bila permintaan campuran, buat part mekaniknya di Sculta, ekspor GLB, lalu lanjutkan sculpting/rigging/render di Blender. Sampaikan pembagian ini dengan jujur, jangan mengklaim Sculta bisa menggantikan semuanya.

## Install lokal yang sudah terverifikasi

- Paket npm `sculta-3d` versi 0.5.1, lisensi GPL-3.0-or-later, repo resmi wrong-nebula/sculta.
- Terinstall lokal di `~/workspace/open-source-apps/sculta/` (node_modules/sculta-3d), total sekitar 3,4 MB, tanpa dependensi npm tambahan, tanpa install script.
- Node lokal: `~/workspace/tools/node/bin/node` (v24.11.0). Node belum tentu ada di PATH, jadi awali perintah dengan PATH itu.
- Tanpa API key dan tanpa kartu. CLI tidak mengirim telemetry; kata "telemetry" di server MCP hanya log lokal di mesin sendiri. Skill ini memakai CLI, bukan MCP.
- Lisensi GPL-3.0: pemakaian lokal bebas; bila mendistribusikan ulang alatnya atau turunan kodenya, patuhi GPL. Model hasil buatan sendiri adalah karya pengguna.

## Cara kerja

1. Baca referensi bahasa bila perlu: `sculta spec` untuk inti, `sculta spec --topic deform|curves|uv|remesh|scene` untuk lanjutan.
2. Tulis script `.sculta` di folder proyek pengguna, bukan di folder skill. Sumbu Z ke atas, satuan default meter; pakai `units("mm")` untuk part kecil bila lebih masuk akal, dan sebutkan satuannya di laporan.
3. Evaluasi selalu dengan `--strict` supaya hasil non-manifold ditolak, bukan diam-diam lolos. Tambahkan `--critique` untuk kritik bentuk.
4. Ekspor format yang diminta dan render pratinjau PNG dalam perintah yang sama.
5. Verifikasi dari output alat: `WT=ok`, `NM=0`, volume, bounding box, ukuran file, dan lihat PNG pratinjaunya. Laporkan angka itu, jangan hanya bilang "selesai".
6. Perhatikan catatan scene: tanpa `--scene`, hanya part terakhir yang diekspor/dirender. Pakai `--scene` bila semua objek harus ikut.

Contoh perintah:

```bash
export PATH="$HOME/workspace/tools/node/bin:$PATH"
~/workspace/open-source-apps/sculta/node_modules/.bin/sculta eval --strict --critique \
  --out part.glb --render part.png part.sculta
~/workspace/open-source-apps/sculta/node_modules/.bin/sculta eval --strict --out part.stl part.sculta
~/workspace/open-source-apps/sculta/node_modules/.bin/sculta eval --strict --out part.step part.sculta
```

Contoh Sculta-Pipe bracket mounting yang sudah teruji watertight ada di `examples/bracket.sculta`.

## Aturan modeling

- Gunakan selector semantik (`vertical`, `top_rim`, `bottom_rim`, `outer_rim`, `top`, `sides`), bukan indeks vertex rapuh.
- Beri bevel pada tepi tajam part mekanik supaya terlihat nyata dan aman dicetak.
- Lubang baut dibuat dengan `cut(cyl(...), at=[...])` dalam satu operasi untuk semua posisi.
- Material cukup `mat(...)` dengan warna, metallic, roughness; jangan menjanjikan material realistis seperti render Cycles.
- Bila strict menolak hasil, perbaiki geometrinya; jangan mematikan strict untuk memaksa lolos tanpa memberi tahu pengguna.
- Simpan script `.sculta` bersama hasil ekspor supaya model bisa diubah parametrik nanti.

## Laporan hasil

Sebutkan: nama model, satuan dan ukuran bounding box, status watertight/manifold dari output, format dan ukuran file ekspor, serta link/file pratinjau PNG. Bila sebagian pekerjaan harus lanjut di Blender, katakan bagian mana dan kenapa.
