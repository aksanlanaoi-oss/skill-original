#!/usr/bin/env node
// Formatter tabel ide dari keluaran JSON saring_ide.py --json.
// Node stdlib saja. Pakai: python3 saring_ide.py input.json --json | node format_tabel.js
// atau: node format_tabel.js hasil.json
const fs = require("fs");

function baca() {
  if (process.argv[2]) return fs.readFileSync(process.argv[2], "utf8");
  return fs.readFileSync(0, "utf8");
}

const hasil = JSON.parse(baca());
const rupiah = (n) => "Rp" + Number(n).toLocaleString("id-ID");

console.log(`Budget ${rupiah(hasil.budget)} | jangkar: ${hasil.jangkar_radius.join(", ") || "-"}`);
console.log("");
console.log("| Skor /30 | Ide | Impas pembeli/hari |");
console.log("|---:|---|---:|");
for (const ide of hasil.lolos) {
  console.log(`| ${ide.skor} | ${ide.nama} | ${ide.impas_pembeli_hari} |`);
}
console.log("");
console.log(`Ide gugur: ${hasil.gugur.length}`);
for (const g of hasil.gugur) {
  console.log(`- ${g.nama}: ${g.alasan.join("; ")}`);
}
