#!/usr/bin/env bash
set -euo pipefail
D=bianchi-klein-q-chabauty
GP=${GP:-tools-pari/installed/usr/bin/gp}
run_gp() {
 "$GP" -fq -s 1500000000 "$D/$1.gp" >"$D/$1.log" 2>&1
 ! grep -q '\*\*\*' "$D/$1.log"
}
rm -f "$D"/{small-data.gp,transform.gp,anti-transform-data.gp,anti-jmap-data.gp,high-projective-data.gp}
python "$D/small-model.py" > "$D/small-model.log"
run_gp local-frame
run_gp anti-transform
python "$D/anti-jmap.py" > "$D/anti-jmap.log"
run_gp points-j
run_gp anti-j
run_gp new-curve
run_gp anti-curves
run_gp high-projective-audit
python "$D/coleman-bound.py" > "$D/coleman-bound.log"
python "$D/local-bound.py" > "$D/local-bound.log"
g++ -O3 -std=c++17 "$D/point-search.cpp" -o /tmp/klein-q-direct-search
/tmp/klein-q-direct-search 10000 > "$D/point-search.log"
g++ -O3 -std=c++17 "$D/anti-search.cpp" -o /tmp/klein-q-anti-search
/tmp/klein-q-anti-search 10000 > "$D/anti-search.log"
g++ -O3 -std=c++17 "$D/jac-count.cpp" -o /tmp/klein-q-jac-count
/tmp/klein-q-jac-count < "$D/jac-input.txt" > "$D/jac-count.log"
grep -q 'PASS high conductor line field' "$D/high-projective-audit.log"
grep -q 'PASS both curves #C' "$D/local-bound.log"
echo 'PASS bounded searches, exact twin-model equivalence, reconstructed partner curves and point bounds'
