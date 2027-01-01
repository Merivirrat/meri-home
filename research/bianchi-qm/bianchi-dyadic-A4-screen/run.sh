#!/bin/bash
set -euo pipefail
D=bianchi-dyadic-A4-screen
GP=${GP:-tools-pari/installed/usr/bin/gp}
"$GP" -fq "$D/scope.gp" > "$D/scope-models.gp" 2>"$D/scope-error.log"
! grep -q '\*\*\*' "$D/scope-error.log"
for x in conductor-audit extra-j-audit model-audit screen relative-audit resolvent-audit screen3; do
 "$GP" -fq -s 3000000000 "$D/$x.gp" >"$D/$x.log" 2>&1
 ! grep -q '\*\*\*' "$D/$x.log"
done
python "$D/collect.py" >"$D/collect.log"
grep -q '2-pruning 140 3-pruning 2 union 142' "$D/collect.log"
echo 'PASS certified controls full local orientation screen'
