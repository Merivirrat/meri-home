#!/usr/bin/env bash
set -euo pipefail
D=bianchi-klein-gaussian-points
GP=${GP:-tools-pari/installed/usr/bin/gp}
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python "$D/models.py" > "$D/models.log"
g++ -std=c++17 -O3 "$D/search.cpp" -o "$tmp"
"$tmp" 100 < "$D/models.txt" > "$D/search-100.log"
grep -q 'mode 1 affine height 100 exact checks 10656712 points 1' "$D/search-100.log"
grep -q 'mode 2 affine height 100 exact checks 10633498 points 0' "$D/search-100.log"
python "$D/jmap.py" > "$D/jmap.log"
rm -f "$D/newj.gp" "$D/newcurve.gp" "$D/transform.gp"
for f in infinity transforms direct-j-fast recover isogeny-check; do
 "$GP" -fq -s 2000000000 "$D/$f.gp" > "$D/$f.log" 2>&1
 ! grep -q '\*\*\*' "$D/$f.log"
 grep -q 'PASS' "$D/$f.log"
done
echo 'PASS Gaussian height-100 control with exact degree-two isogeny'
