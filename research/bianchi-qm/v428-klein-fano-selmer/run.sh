#!/usr/bin/env bash
set -euo pipefail
D=bianchi-klein-fano-selmer
GP=${GP:-tools-pari/installed/usr/bin/gp}
run_gp() {
 "$GP" -fq -s 2000000000 "$D/$1.gp" >"$D/$1.log" 2>&1
 ! grep -q '\*\*\*' "$D/$1.log"
}
rm -f "$D"/{qfield-data.gp,qnorm-kernel.gp,S-principal-norms-big.txt,qleft.gp} 2>/dev/null || true
rm -f "$D/qnorm-kernel.gp"
python "$D/group.py" > "$D/group.log"
python "$D/ordinary.py" > "$D/ordinary.log"
python "$D/finite-h1.py" > "$D/finite-h1.log"
grep -q 'PASS both Fano integral projectors' "$D/group.log"
run_gp field
grep -q 'PASS exact relative and absolute' "$D/field.log"
run_gp independent
grep -q 'PASS actual S-units independent' "$D/independent.log"
run_gp S-principal-big
grep -q 'PASS exact S-principal ideals' "$D/S-principal-big.log"
python "$D/S-class-bound.py" >"$D/S-class-bound.log"
grep -q 'PASS S-class group' "$D/S-class-bound.log"
run_gp qsplit-tests
grep -q 'PASS split prime squareclass' "$D/qsplit-tests.log"
run_gp norm-audit
grep -q 'PASS all12' "$D/norm-audit.log"
python "$D/split-sieve.py" >"$D/split-sieve.log"
grep -q 'remaining upper dimension 7' "$D/split-sieve.log"
run_gp local-both
grep -q 'dyadic etale alternatives sizes 8 4' "$D/local-both.log"
grep -q 'PASS exact local necessary' "$D/local-both.log"
echo 'PASS unconditional Klein Q control rank bounds co1<=3, co2<=2'
