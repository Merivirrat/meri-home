#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
GP=${GP:-gp}
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
SRC=${1:-}
if [ -n "$SRC" ]; then
    SRC=$(realpath "$SRC")
fi
cp "$DIR/minimize.gp" "$DIR/inert_traces.py" "$DIR/classical_table.py" "$WORK/"
cd "$WORK"
"$GP" -q -f minimize.gp > minimize.log 2>&1
if grep -q '\*\*\*' minimize.log; then cat minimize.log; exit 1; fi
python3 inert_traces.py > inert_traces.log
for f in minimize.log inert_traces.log; do
  cmp "$f" "$DIR/$f"; echo "$f: byte-identical"
done
if [ -n "$SRC" ]; then
  python3 classical_table.py "$SRC" > classical_table.csv 2>classical_table.log
  for f in classical_table.csv classical_table.log; do
    cmp "$f" "$DIR/$f"; echo "$f: byte-identical"
  done
fi
echo "Minimal conductor, character identities, and inert coefficient fields replayed."
