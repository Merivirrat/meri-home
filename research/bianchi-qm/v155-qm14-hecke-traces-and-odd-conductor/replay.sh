#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
GP=${GP:-gp}
W=$(mktemp -d);trap 'rm -rf "$W"' EXIT HUP INT TERM
for f in twist_conjugacy cluster good_clusters; do
 "$GP" -q -f -s 500000000 "$DIR/$f.gp" >"$W/$f.log" 2>&1
 if grep -q '\*\*\*' "$W/$f.log"; then cat "$W/$f.log"; exit 1; fi
 cmp "$W/$f.log" "$DIR/$f.log"
 echo "$f exact"
done
python "$DIR/check_clusters.py" >"$W/check_clusters.log";cmp "$W/check_clusters.log" "$DIR/check_clusters.log"
python "$DIR/hecke_table.py" >"$W/hecke_table.csv";cmp "$W/hecke_table.csv" "$DIR/hecke_table.csv"
echo "Cluster decisions and all400 traces exact"
