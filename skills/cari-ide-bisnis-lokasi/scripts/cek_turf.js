#!/usr/bin/env node
/* Cek geospasial JS dengan Turf lokal: jarak, lingkaran catchment,
   point-in-polygon, convex hull + luas. Pakai folder node skill.
   Pakai: node cek_turf.js input.json */
const fs = require('fs');
const path = require('path');
const nodeModules = path.join(__dirname, '..', 'node', 'node_modules');
function muat(nama) {
  try { return require(path.join(nodeModules, '@turf', nama)); }
  catch (e) { return null; }
}
const distance = muat('distance'), circle = muat('circle'),
  pip = muat('boolean-point-in-polygon'), convex = muat('convex'),
  area = muat('area'), helpers = muat('helpers');
if (!distance || !circle || !pip || !convex || !area || !helpers) {
  console.log(JSON.stringify({fallback: 'Turf lokal tidak tersedia; install di folder node skill atau pakai geospasial_lengkap.py'}));
  process.exit(0);
}
const data = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const titik = helpers.point([data.titik.lng, data.titik.lat]);
const tempat = [];
for (const t of data.tempat_terverifikasi || []) {
  if ((t.peran || '').toUpperCase().includes('KONFLIK')) continue;
  const o = (t.observasi || []).find(o => o.lat != null && o.lng != null);
  if (o) tempat.push({nama: t.nama, lat: o.lat, lng: o.lng});
}
const hasil = tempat.map(t => ({
  nama: t.nama,
  jarak_m: Math.round(distance.default(titik, helpers.point([t.lng, t.lat]),
    {units: 'kilometers'}) * 1000)}));
const cincin = {};
for (const r of [250, 500, 1000]) {
  const poligon = circle.default(titik, r / 1000, {units: 'kilometers', steps: 64});
  cincin[r + 'm'] = tempat.filter(t =>
    pip.default(helpers.point([t.lng, t.lat]), poligon)).map(t => t.nama);
}
const fc = helpers.featureCollection(
  tempat.map(t => helpers.point([t.lng, t.lat])));
const hull = convex.default(fc);
console.log(JSON.stringify({
  mesin: 'Turf lokal (distance/circle/boolean-point-in-polygon/convex/area)',
  catatan_jarak: 'garis lurus, bukan jarak tempuh jalan',
  jarak_turf_m: hasil, catchment_turf: cincin,
  luas_hull_km2: hull ? Math.round(area.default(hull) / 1e6 * 10000) / 10000 : null
}, null, 2));
