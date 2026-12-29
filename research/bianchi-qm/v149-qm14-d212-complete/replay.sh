#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
GP=${GP:-gp}
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
FILES="field_torsion A_dual_full2 independent_A_dual_rank A_chabauty independent_A_chabauty independent_B_rank"
for f in $FILES; do cp "$DIR/$f.gp" "$WORK/"; done
cd "$WORK"
for f in $FILES; do
  "$GP" -q -f "$f.gp" > "$f.log" 2>&1
  if grep -q '\*\*\*' "$f.log"; then cat "$f.log"; exit 1; fi
  cmp "$f.log" "$DIR/$f.log"
  echo "$f.log: byte-identical"
done
echo "D212 exact torsion, rank-one A, two independent Chabauty checks and rank-two B all passed."
