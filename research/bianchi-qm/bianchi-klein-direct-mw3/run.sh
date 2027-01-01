#!/usr/bin/env bash
set -euo pipefail
D=bianchi-klein-direct-mw3
GP=${GP:-tools-pari/installed/usr/bin/gp}
python "$D/good.py" >"$D/good.log"
"$GP" -fq -s 2000000000 "$D/count.gp" >"$D/count.log" 2>&1
! grep -q '\*\*\*' "$D/count.log"
grep -q 'PASS exact reduction group orders' "$D/count.log"
python "$D/formal.py" 9 3 >"$D/formal3.log"
grep -q 'generator formal log coordinates (2, 1, 1) (1, 0, 2)' "$D/formal3.log"
for p in 5 11 17; do python "$D/saturation.py" "$p" "$p" >"$D/sat-div$p.log"; done
grep -Fq 'saturation test 11 7 kernel [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6)]' "$D/sat-div11.log"
grep -Fq 'saturation test 17 7 kernel [(0, 0), (1, 5), (2, 3), (3, 1), (4, 6), (5, 4), (6, 2)]' "$D/sat-div17.log"
grep -Fq 'saturation test 5 13 kernel [(0, 0), (1, 7), (2, 1), (3, 8), (4, 2), (5, 9), (6, 3), (7, 10), (8, 4), (9, 11), (10, 5), (11, 12), (12, 6)]' "$D/sat-div5.log"
grep -Fq 'saturation test 17 13 kernel [(0, 0), (1, 6), (2, 12), (3, 5), (4, 11), (5, 4), (6, 10), (7, 3), (8, 9), (9, 2), (10, 8), (11, 1), (12, 7)]' "$D/sat-div17.log"
python "$D/residue-generic.py" 5 5 >"$D/res-full5.log"
grep -Fq 'PASS exact saturated-primary residue sieve [(0, 1, 0), (1, 0, 4), (1, 1, 4), (1, 4, 4)]' "$D/res-full5.log"
python "$D/formal.py" 25 5 >"$D/formal5.log"
grep -Fq 'possible digits [4] coefficients [(1, 4)]' "$D/formal5.log"
echo 'PASS full p5 MW reduction plus transverse annihilator #C(Q)<=3'
