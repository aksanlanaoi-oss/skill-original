#!/usr/bin/env node
// Validator input budget/titik/radius + katalog tepat 13 subagent.
// Node stdlib saja. Pakai: node validasi_input.js input.json
const fs = require("fs");
const path = require("path");

function gagal(pesan) {
  console.error("Input tidak valid: " + pesan);
  process.exit(2);
}

const berkas = process.argv[2];
if (!berkas) gagal("sebutkan file input JSON");
const masukan = JSON.parse(fs.readFileSync(berkas, "utf8"));

if (!Number.isFinite(masukan.budget_rupiah) || masukan.budget_rupiah <= 0) {
  gagal("budget_rupiah harus angka rupiah positif dari pemilik, jangan dikarang");
}
const titik = masukan.titik || {};
if (!Number.isFinite(titik.lat) || titik.lat < -90 || titik.lat > 90) {
  gagal("titik.lat harus koordinat -90..90 dari pemilik/tool, jangan ditebak");
}
if (!Number.isFinite(titik.lng) || titik.lng < -180 || titik.lng > 180) {
  gagal("titik.lng harus koordinat -180..180 dari pemilik/tool, jangan ditebak");
}
const radius = masukan.radius_km === undefined ? 1 : masukan.radius_km;
if (!Number.isFinite(radius) || radius <= 0 || radius > 25) {
  gagal("radius_km harus 0 < radius <= 25");
}
const tempatSah = ["kios", "rumah", "gerobak", "online", "keliling_motor"];
if (masukan.jenis_tempat && !tempatSah.includes(masukan.jenis_tempat)) {
  gagal("jenis_tempat harus salah satu: " + tempatSah.join(", "));
}
for (const daftar of ["jangkar", "pesaing"]) {
  for (const t of masukan[daftar] || []) {
    if (!t.nama || !Number.isFinite(t.lat) || !Number.isFinite(t.lng)) {
      gagal(`setiap ${daftar} wajib nama dan koordinat dari tool/contoh berlabel`);
    }
  }
}

const katalogPath = path.join(__dirname, "..", "references", "katalog-13-subagent.json");
const katalog = JSON.parse(fs.readFileSync(katalogPath, "utf8"));
if (!Array.isArray(katalog.peran) || katalog.peran.length !== 13) {
  gagal(`katalog subagent harus tepat 13 peran, ditemukan ${(katalog.peran || []).length}`);
}
const ids = new Set(katalog.peran.map((p) => p.id));
if (ids.size !== 13) gagal("ID peran subagent harus unik");
if (katalog.maks_paralel_berat !== 3) gagal("maks_paralel_berat harus 3");

console.log(
  `Input valid: budget Rp${masukan.budget_rupiah.toLocaleString("id-ID")}, ` +
  `titik ${titik.lat},${titik.lng}, radius ${radius} km, ` +
  `katalog subagent tepat 13 peran, maks 3 paralel berat.`
);
