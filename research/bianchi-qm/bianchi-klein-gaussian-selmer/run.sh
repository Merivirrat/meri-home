#!/usr/bin/env bash
set -euo pipefail
D=bianchi-klein-gaussian-selmer
GP=${GP:-tools-pari/installed/usr/bin/gp}
run_gp() {
 "$GP" -fq -s 4000000000 "$D/$1.gp" >"$D/$1.log" 2>&1
 ! grep -q '\*\*\*' "$D/$1.log"
}
rm -f "$D"/{field-data.gp,units-data.gp,left.gp,local-data.gp,conductor-fast-data.gp}
python "$D/inertia.py" >"$D/inertia.log"
run_gp field
run_gp class
run_gp units
grep -q 'norm kernel dim 16' "$D/units.log"
run_gp independent
grep -q 'rank 23' "$D/independent.log"
run_gp split-tests
python "$D/split-sieve.py" >"$D/split-sieve.log"
grep -q 'remaining upper dimension 9' "$D/split-sieve.log"
run_gp local-linear
grep -q 'partial dyadic local upper space sizes 32 16' "$D/local-linear.log"
run_gp dyadic-conductor-fast
grep -q 'co1 surviving conditional rank upper dim 3' "$D/dyadic-conductor-fast.log"
grep -q 'co2 surviving conditional rank upper dim 4' "$D/dyadic-conductor-fast.log"
run_gp dyadic-dim
grep -q 'co1 candidate dimension 3.*conditional rank upper 1' "$D/dyadic-dim.log"
grep -q 'co2 candidate dimension 4.*conditional rank upper 4' "$D/dyadic-dim.log"
echo 'PASS conditional Gaussian rank upper bounds 1 and 4; S-class hypothesis retained'
