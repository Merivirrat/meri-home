#!/usr/bin/env bash
set -euo pipefail
D=bianchi-mod7-gaussian
GP=${GP:-tools-pari/installed/usr/bin/gp}
rm -f "$D"/{coeff-pairs.txt,jmap-data.gp}
"$GP" -fq -s 2000000000 "$D/export-coeff.gp" >"$D/export-coeff.log" 2>&1
! grep -q '\*\*\*' "$D/export-coeff.log"
grep -q 'PASS exact Gaussian coefficient export' "$D/export-coeff.log"
python "$D/klein-jmap.py" >"$D/klein-jmap.log"
grep -q 'PASS exact Gaussian Klein j-map' "$D/klein-jmap.log"
"$GP" -fq -s 2000000000 "$D/posthoc-jfiber.gp" >"$D/posthoc-jfiber.log" 2>&1
! grep -q '\*\*\*' "$D/posthoc-jfiber.log"
grep -q 'PASS exact complete rational j-reference fiber' "$D/posthoc-jfiber.log"
echo 'PASS exact Gaussian invariant normalization and complete reference-j fiber'
