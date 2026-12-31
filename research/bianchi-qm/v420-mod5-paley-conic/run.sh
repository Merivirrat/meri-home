#!/usr/bin/env bash
set -euo pipefail
D=bianchi-mod5-paley-conic
GP=$(realpath "${GP:-tools-pari/installed/usr/bin/gp}")
run_gp() {
  "$GP" -fq -s 2000000000 "$D/$1.gp" > "$D/$2.log" 2>&1
  ! grep -q '\*\*\*' "$D/$2.log"
}
rm -f "$D/d3-conic-data.gp" "$D/d3-reduced.gp" "$D/d3-jmap-data.gp" "$D/d3-source.gp" "$D/d3-reference-data.gp" "$D/d3-E2-x.gp"
python "$D/group.py" > "$D/group.log"
grep -q 'PASS all 480' "$D/group.log"
run_gp d3-field d3-field
grep -q 'PASS exact Paley' "$D/d3-field.log"
run_gp d3-reduce d3-reduce
grep -q 'PASS reduced conics' "$D/d3-reduce.log"
run_gp d3-jmap d3-jmap
grep -q 'PASS both source-only j maps' "$D/d3-jmap.log"
run_gp d3-make-source d3-source
grep -q 'SOURCE input' "$D/d3-source.log"
run_gp d3-reference d3-reference
grep -q 'PASS two actual source-only' "$D/d3-reference.log"
run_gp d3-posthoc d3-posthoc
grep -q 'PASS posthoc' "$D/d3-posthoc.log"
echo 'PASS complete source-only Paley level5 inversion'
