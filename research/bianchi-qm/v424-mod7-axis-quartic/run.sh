#!/usr/bin/env bash
set -euo pipefail
D=bianchi-mod7-axis-quartic
if [[ -z "${GP:-}" ]]; then
  if [[ -x tools-pari/installed/usr/bin/gp ]]; then GP=tools-pari/installed/usr/bin/gp; else GP=$(command -v gp); fi
fi
GP=$(realpath "$GP"); export GP
run_gp() {
 "$GP" -fq -s 2000000000 "$D/$1.gp" > "$D/$1.log" 2>&1
 ! grep -q '\*\*\*' "$D/$1.log"
}
rm -f "$D"/{line-data.gp,axis-group-data.gp,block-data.gp,axis-control-data.gp,compact-data.gp,axis-reference-data.gp}
run_gp line-field
grep -q 'PASS actual degree8' "$D/line-field.log"
python "$D/group.py" > "$D/group.log"
grep -q 'PASS signed 42' "$D/group.log"
python "$D/block-audit.py" > "$D/block-audit.log"
grep -q 'PASS unmarked source-only labels' "$D/block-audit.log"
run_gp source-only-axis
grep -q 'PASS SOURCE ONLY' "$D/source-only-axis.log"
run_gp compact-quartics
grep -q 'PASS compact quartics' "$D/compact-quartics.log"
python "$D/klein-jmap.py" > "$D/klein-jmap.log"
grep -q 'PASS exact ternary Klein j-map' "$D/klein-jmap.log"
# Only now regenerate the independent reference-assisted control and compare.
run_gp axis-reference
grep -q 'PASS exact degree42 field' "$D/axis-reference.log"
run_gp compare-labels
grep -q 'PASS reference-assisted and source-only' "$D/compare-labels.log"
echo 'PASS complete source-only degree42 Klein quartic control'
