#!/usr/bin/env bash
set -euo pipefail
D=bianchi-mod25-hecke-Qi
GP=$(realpath "${GP:-tools-pari/installed/usr/bin/gp}")
run_gp() {
  "$GP" -fq -s 1500000000 "$D/$1.gp" > "$D/$2.log" 2>&1
  ! grep -q '\*\*\*' "$D/$2.log"
}
python "$D/family.py"
rm -f "$D/trace-data.gp" "$D/recovered.gp" "$D/principal-norms.txt"
run_gp make-input input
run_gp discriminant discriminant
grep -q 'PASS irreducible' "$D/discriminant.log"
(cd "$D"; "$GP" -fq -s 1800000000 principal.gp > principal.log 2>&1; ! grep -q '\*\*\*' principal.log; grep -q 'PASS 6245' principal.log; python class5-bound.py Qi > class5-bound.log; grep -q 'PASS class group' class5-bound.log)
run_gp recover recover
grep -q 'BLIND TRACE RECOVERY PASS' "$D/recover.log"
run_gp validate validate
grep -q 'POSTHOC Q(i) CUSP CONTROL PASS' "$D/validate.log"
echo 'PASS complete genuine Q(i) control'
