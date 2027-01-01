#!/usr/bin/env bash
set -euo pipefail
D=bianchi-klein-gaussian-rank
GP=${GP:-tools-pari/installed/usr/bin/gp}
python "$D/good.py" >"$D/good.log"
rm -f "$D"/{flex-data,triangle-data,cubic-data,R-data,fake-class}.gp
for x in count flex triangle residual independent; do
 "$GP" -fq -s 2000000000 "$D/$x.gp" >"$D/$x.log" 2>&1
 ! grep -q '\*\*\*' "$D/$x.log"
done
grep -Fq 'witness Gaussian split prime 433 i=179 roots and symbols [[193, 202, 221, 229, 257, 315], [-1, -1, 1, 1, 1, -1]]' "$D/independent.log"
grep -Fq '5 i=2 N=[6, 36, 126] #J=156' "$D/count.log"
grep -Fq '5 i=3 N=[6, 56, 126] #J=216' "$D/count.log"
grep -Fq '13 i=5 N=[14, 170, 2198] #J=2198' "$D/count.log"
echo 'PASS true and fake Gaussian descent rank lower bound >=2'
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
g++ -O3 -std=c++17 "$D/verify-count.cpp" -o "$tmp"
"$tmp" > "$D/verify-count.log"
grep -Fq '5 i=2 point counts 6 36 126' "$D/verify-count.log"
grep -Fq '5 i=3 point counts 6 56 126' "$D/verify-count.log"
grep -Fq '13 i=5 point counts 14 170 2198' "$D/verify-count.log"
grep -Fq '13 i=8 point counts 14 248 2198' "$D/verify-count.log"
echo 'PASS independent direct point counts'
