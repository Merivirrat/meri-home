#!/usr/bin/env bash
set -euo pipefail
D=bianchi-klein-direct-p5
GP=${GP:-tools-pari/installed/usr/bin/gp}
python "$D/good.py" > "$D/good.log"
"$GP" -fq -s 2000000000 "$D/count5.gp" > "$D/count5.log" 2>&1
! grep -q '\*\*\*' "$D/count5.log"
grep -q 'PASS exact field-point counts' "$D/count5.log"
python "$D/km.py" 5 5 >"$D/km5.log"
grep -q 'PASS reduction group annihilation' "$D/km5.log"
python "$D/formal.py" 25 5 >"$D/formal5.log"
grep -q 'generator formal log coordinates (2, 2, 3) (3, 4, 2)' "$D/formal5.log"
grep -q 'PASS formal log annihilator' "$D/formal5.log"
echo 'PASS direct Klein first-order Chabauty #C(Q)<=5 and 5-saturation'
