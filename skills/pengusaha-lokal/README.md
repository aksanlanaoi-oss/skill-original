# Skill Pengusaha Lokal

Skill Pengusaha Lokal — skill founder/startup lengkap untuk umum, dengan sistem 1000 pelanggan uji
coba bertahap 10-100-1000 yang etis dan katalog 100 peran subagent dalam
gelombang antrean.

## Install
```bash
git clone <repo-ini> pengusaha-lokal
cp -r pengusaha-lokal ~/.claude/skills/  # atau direktori skills agent Anda
cd pengusaha-lokal
python3 scripts/funnel_1000.py --target 1000
python3 scripts/rencana_gelombang.py --peran 20
python3 scripts/bukti_pilot.py examples/contoh-bukti-pilot.csv --target examples/contoh-target-pilot.json --contoh
bash scripts/jalankan.sh examples/contoh-input.json hasil-contoh
```
Dependensi: Python 3 dan Node.js stdlib saja, tanpa API key berbayar.
Lisensi MIT untuk kode orisinal skill ini.

## Bukti, bukan klaim
Skill ini menyertakan modul bukti pilot 14 hari tahap 10 pelanggan
pertama (`references/modul-bukti-pilot.md`): kriteria ditetapkan sebelum
mulai, funnel nyata dicatat per orang, dan status tiap klaim hanya naik
dari data pemakaian nyata. Hasil data contoh selalu berlabel CONTOH dan
statusnya tetap belum terbukti.

## English summary
A complete founder/startup skill: customer discovery to retention and unit
economics, an ethical 10-100-1000 test-customer system, 100 agent roles run
in coordinated waves (max 3 heavy at once), and stdlib scripts for funnel,
cohort, survey, unit economics, experiments, and reporting. No promise of
customers or revenue; no fake accounts, bots, fake reviews, or spam.

## Catatan nama
Skill baru buatan bersama pengguna dan asisten ini semula bernama `founder-startup-lengkap`; diganti menjadi **Skill Pengusaha Lokal** atas keputusan pengguna pada 2026-12-26. Ini bukan skill dari repo founder-skill.
