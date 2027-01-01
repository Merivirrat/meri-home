#!/usr/bin/env bash
set -euo pipefail
D=bianchi-mod7-gaussian
if [[ -z "${GP:-}" ]]; then
  if [[ -x tools-pari/installed/usr/bin/gp ]]; then GP=tools-pari/installed/usr/bin/gp; else GP=$(command -v gp); fi
fi
GP=$(realpath "$GP"); export GP
run_gp() {
 "$GP" -fq -s 3000000000 "$D/$1.gp" > "$D/$1.log" 2>&1
 ! grep -q '\*\*\*' "$D/$1.log"
}
rm -f "$D"/{line-data.gp,split-primes.txt,block-data.gp,axis-control-data.gp,compact-data.gp,quartic-primes.txt,direct-compact-data.gp}
run_gp line-field
grep -q 'PASS genuine Q(i)' "$D/line-field.log"
"$GP" -fq "$D/split-primes.gp" > "$D/split-primes.txt" 2>&1
! grep -q '\*\*\*' "$D/split-primes.txt"
python "$D/block-gaussian.py" > "$D/block-gaussian.log"
grep -q 'PASS all split primes' "$D/block-gaussian.log"
run_gp source-only-axis
grep -q 'PASS GAUSSIAN SOURCE ONLY' "$D/source-only-axis.log"
run_gp compact-quartics
grep -q 'PASS both compact quartics' "$D/compact-quartics.log"
"$GP" -fq "$D/quartic-primes.gp" > "$D/quartic-primes.txt" 2>&1
! grep -q '\*\*\*' "$D/quartic-primes.txt"
python "$D/direct-quartics.py" > "$D/direct-quartics.log"
grep -q 'PASS source-only Gaussian compact quartics' "$D/direct-quartics.log"
run_gp compare-direct
grep -q 'PASS raw exact equality' "$D/compare-direct.log"
echo 'PASS genuine Bianchi Gaussian source-only Klein quartics'
