#!/usr/bin/env bash
set -euo pipefail
D=bianchi-mod7-septic-inverse
GP=${GP:-tools-pari/installed/usr/bin/gp}
gp_run() {
  "$GP" -fq -s 1000000000 "$D/$1.gp" >"$D/$2" 2>&1
  ! grep -q '\*\*\*' "$D/$2"
}
rm -f "$D"/{line7.gp,relative8.gp,descended8.gp,gaussian-line7.gp,gaussian-relative8.gp,gaussian-descended8.gp}
gp_run q-source q-primes.txt
python "$D/fano-inverse.py" > "$D/fano-inverse.log"
grep -q 'PASS source-only septic to octic' "$D/fano-inverse.log"
gp_run q-descend q-descend.log
grep -q 'PASS descent to Q without' "$D/q-descend.log"
gp_run export-gaussian gaussian-septic.txt
python "$D/prepare-gaussian.py"
gp_run gaussian-source gaussian-primes.txt
python "$D/fano-gaussian.py" > "$D/fano-gaussian.log"
grep -q 'PASS source-only Gaussian septic to relative octic' "$D/fano-gaussian.log"
gp_run gaussian-descend gaussian-descend.log
grep -q 'PASS descent to Q(i)' "$D/gaussian-descend.log"
# Original octics enter only here.
gp_run q-compare q-compare.log
gp_run gaussian-compare gaussian-compare.log
grep -q PASS "$D/q-compare.log"
grep -q PASS "$D/gaussian-compare.log"
echo 'PASS both source-only septic-to-octic inverse controls'
