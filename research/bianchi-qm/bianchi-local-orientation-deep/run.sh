#!/bin/bash
set -euo pipefail
D=bianchi-local-orientation-deep
GP=${GP:-tools-pari/installed/usr/bin/gp}
rm -f "$D/scan-data.gp"
"$GP" -fq -s 3000000000 "$D/scan.gp" >"$D/scan.log" 2>&1
! grep -q '\*\*\*' "$D/scan.log"
"$GP" -fq -s 3000000000 "$D/verify-minimal.gp" >"$D/verify-minimal.log" 2>&1
! grep -q '\*\*\*' "$D/verify-minimal.log"
grep -q 'PASS 31 independent direct point counts and exact depth criterion 26' "$D/verify-minimal.log"
grep -q 'PASS 59 independent direct point counts and exact depth criterion 64' "$D/verify-minimal.log"
echo 'PASS high-depth orientation witness screen'
