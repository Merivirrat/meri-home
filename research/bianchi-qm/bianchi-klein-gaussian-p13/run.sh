#!/usr/bin/env bash
set -euo pipefail
D=bianchi-klein-gaussian-p13
E=bianchi-klein-gaussian-p5
for i in 5 8; do
 python "$D/sat13.py" 169 13 "$i" > "$D/sat13-$i.log"
 python "$D/formal.py" 169 13 "$i" > "$D/formal13-$i.log" &
done
wait
python "$D/joint.py" > "$D/joint.log"
for i in 2 3; do python "$E/formal.py" 25 5 "$i" > "$E/formal5-$i.log" & done
wait
python "$E/joint.py" > "$E/joint.log"
python "$D/remote.py" 5 5 2 > "$D/remote-5.log"
python "$D/cross.py" > "$D/cross.log"
grep -q '^PASS conditional' "$D/cross.log"
echo 'PASS exact conditional Q(i) classification assuming Jac rank=2'
