#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
GP=${GP:-gp}
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
for f in rank_independent chabauty; do cp "$DIR/$f.gp" "$WORK"; done
cd "$WORK"
for f in rank_independent chabauty; do
  "$GP" -q -f "$f.gp" > "$f.log" 2>&1
  if grep -q '\*\*\*' "$f.log"; then cat "$f.log"; exit 1; fi
  cmp "$f.log" "$DIR/$f.log"
  echo "$f.log: byte-identical"
done
echo "j=2/5 exact rank and 496-chart Chabauty passed."
