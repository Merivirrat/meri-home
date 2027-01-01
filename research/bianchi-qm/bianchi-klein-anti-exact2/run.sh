#!/usr/bin/env bash
set -euo pipefail
D=bianchi-klein-anti-exact2
GP=${GP:-tools-pari/installed/usr/bin/gp}
python "$D/good.py" >"$D/good.log"
"$GP" -fq -s 2000000000 "$D/count.gp" >"$D/count.log" 2>&1
! grep -q '\*\*\*' "$D/count.log"
grep -q 'Jac(F5) order 156' "$D/count.log"
grep -q 'Jac(F11) order 1400' "$D/count.log"
rm -f "$D/R-eval.txt"
"$GP" -fq -s 2000000000 "$D/R-integral.gp" >"$D/R-integral.log" 2>&1
! grep -q '\*\*\*' "$D/R-integral.log"
grep -q 'PASS actual integral R order' "$D/R-integral.log"
python "$D/formal.py" 25 5 > "$D/formal5.log"
grep -Fq 'generator formal log coordinates (4, 0, 4) (0, 2, 0)' "$D/formal5.log"
grep -Fq 'possible digits [0] coefficients [(3, 2)]' "$D/formal5.log"
grep -Fq 'possible digits [0] coefficients [(2, 2)]' "$D/formal5.log"
grep -Fq 'possible digits [1] coefficients [(4, 2)]' "$D/formal5.log"
python "$D/formal2.py" 125 5 > "$D/formal2.log"
grep -Fq 'formal generator coords mod25 (4, 10, 24) (10, 12, 20)' "$D/formal2.log"
grep -Fq 'P0 second-order coefficients (after dividing 5) 2 0 digits [0]' "$D/formal2.log"
python "$D/lastdisk.py" 11 11 > "$D/lastdisk.log"
grep -q 'PASS all twelve F11 points exclude four extra p5 disks' "$D/lastdisk.log"
echo 'PASS exact anti Klein Q rational point set of size two'
