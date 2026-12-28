#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
INPUT="${1:-examples/contoh-input.json}"; OUT="${2:-hasil-contoh}"; mkdir -p "$OUT"
node scripts/validasi_input.js "$INPUT" | tee "$OUT/validasi.txt"
${PYTHON:-python3} scripts/funnel_1000.py --target 1000 | tee "$OUT/funnel-1000.txt"
${PYTHON:-python3} scripts/kohort_retensi.py examples/contoh-kohort.csv | tee "$OUT/kohort.txt"
${PYTHON:-python3} scripts/analisis_survei.py examples/contoh-survei.csv | tee "$OUT/survei.txt"
${PYTHON:-python3} scripts/unit_economics.py | tee "$OUT/unit-economics.txt"
${PYTHON:-python3} scripts/rencana_gelombang.py --peran 20 | tee "$OUT/gelombang-100-peran.txt"
${PYTHON:-python3} scripts/laporan_founder.py "$INPUT" | tee "$OUT/laporan-founder.md"
echo "selesai: $OUT"
