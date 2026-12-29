#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
GP=${GP:-gp}
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
cp "$DIR"/independent_gaussian_local.py "$DIR"/independent_rank56.gp "$DIR"/independent_chabauty.gp "$WORK"
cd "$WORK"
python3 independent_gaussian_local.py > independent_gaussian_local.log
"$GP" -q -f independent_rank56.gp > independent_rank56.log 2>&1
"$GP" -q -f independent_chabauty.gp > independent_chabauty.log 2>&1
for f in independent_gaussian_local.log independent_rank56.log independent_chabauty.log; do
  if grep -q '\*\*\*' "$f"; then cat "$f"; exit 1; fi
  cmp "$f" "$DIR/$f"
  echo "$f: byte-identical"
done
echo "Complete Gaussian assignment, rank-one, Chabauty and 3-sieve checks passed."
