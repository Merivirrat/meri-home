#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
GP=${GP:-gp}
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
for f in independent_rank_2over3 chabauty_2over3 rank_scan rank_scan_rat; do
 "$GP" -q -f -s 300000000 "$DIR/$f.gp" > "$WORK/$f.log" 2>&1
 if grep -q '\*\*\*' "$WORK/$f.log"; then cat "$WORK/$f.log"; exit 1; fi
 cmp "$WORK/$f.log" "$DIR/$f.log"
 echo "$f.log: byte-identical"
done
GP="$GP" "$DIR/j2over5/replay.sh"
