#!/usr/bin/env bash
set -euo pipefail
D=bianchi-projective-quintic
GP=$(realpath "${GP:-tools-pari/installed/usr/bin/gp}")
run_gp() {
 "$GP" -fq -s 2000000000 "$D/$1.gp" > "$D/$1.log" 2>&1
 ! grep -q '\*\*\*' "$D/$1.log"
}
rm -f "$D"/{trace-tables.txt,search-candidates.gp,quintic-blind.gp,vector-data.gp,vector-reduced.gp,field-input-from-hecke.gp,quintic-data.gp,quintic-small.gp}
python "$D/group.py" > "$D/group.log"
grep -q 'PASS all GL2' "$D/group.log"
run_gp trace-tables
grep -q 'PASS 26 signed-projective' "$D/trace-tables.log"
EXE=$(mktemp)
trap 'rm -f "$EXE"' EXIT
g++ -O3 -std=c++17 "$D/search.cpp" -o "$EXE"
"$EXE" 64 > "$D/search64.log" 2>&1
grep -q 'H=64 tests=26 counts 276922881' "$D/search64.log"
run_gp check-box
grep -q 'PASS blind trace-only box' "$D/check-box.log"
run_gp quintic-to-vector
grep -q 'PASS exact cyclic Lagrange' "$D/quintic-to-vector.log"
run_gp reduce-vector
grep -q 'PASS reduced vector fields' "$D/reduce-vector.log"
run_gp field-input
grep -q 'PASS compact Paley vector-field' "$D/field-input.log"
cmp "$D/field-input-from-hecke.gp" bianchi-mod5-paley-conic/d3-field-input.gp
# Independent posthoc branch only after the entire blind field reconstruction.
run_gp compare-source-posthoc
grep -q 'PASS E1 target signed traces' "$D/compare-source-posthoc.log"
run_gp sextic-to-quintic
grep -q 'PASS exact S6 outer pentad' "$D/sextic-to-quintic.log"
run_gp reduce-quintic
grep -q 'PASS reduced projective quintic' "$D/reduce-quintic.log"
cmp "$D/quintic-blind.gp" "$D/quintic-small.gp"
echo 'PASS complete trace-only projective quintic and vector field control'
