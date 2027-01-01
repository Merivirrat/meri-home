#!/usr/bin/env bash
set -euo pipefail
D=bianchi-klein-direct-exact2
GP=${GP:-tools-pari/installed/usr/bin/gp}
python "$D/good.py" > "$D/good.log"
"$GP" -fq -s 2000000000 "$D/count5.gp" > "$D/count.log" 2>&1
! grep -q '\*\*\*' "$D/count.log"
grep -q 'Jac(F5) order 156' "$D/count.log"
grep -q 'Jac(F11) order 1400' "$D/count.log"
python "$D/formal.py" 25 5 > "$D/formal5.log"
grep -Fq 'generator formal log coordinates (2, 2, 3) (3, 4, 2)' "$D/formal5.log"
grep -Fq 'possible digits [] coefficients []' "$D/formal5.log"
grep -Fq 'possible digits [4] coefficients [(1, 1)]' "$D/formal5.log"
grep -Fq 'possible digits [2] coefficients [(0, 2)]' "$D/formal5.log"
grep -Fq 'possible digits [4] coefficients [(2, 4)]' "$D/formal5.log"
python "$D/lastdisk.py" 11 11 > "$D/lastdisk.log"
grep -q 'PASS all 12 F11 points exclude all three extra p5 disks' "$D/lastdisk.log"
echo 'PASS exact direct Klein Q rational point set of size two'
