#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
GP=${GP:-gp}
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
for f in mestre torsion_field support; do
 "$GP" -q -f -s 500000000 "$DIR/$f.gp" > "$WORK/$f.log" 2>&1
 if grep -q '\*\*\*' "$WORK/$f.log"; then cat "$WORK/$f.log"; exit 1; fi
 cmp "$WORK/$f.log" "$DIR/$f.log"; echo "$f.log byte-identical"
done
node "$DIR/verify-invariants.js" >"$WORK/invariants.log"; cmp "$WORK/invariants.log" "$DIR/invariants.log"
python "$DIR/point_counts.py" >"$WORK/point_counts.log"; cmp "$WORK/point_counts.log" "$DIR/point_counts.log"
python -W ignore "$DIR/check_mod4.py" >"$WORK/check_mod4.log"; cmp "$WORK/check_mod4.log" "$DIR/check_mod4.log"
echo "All direct invariants, point counts and mod4 logs byte-identical."
