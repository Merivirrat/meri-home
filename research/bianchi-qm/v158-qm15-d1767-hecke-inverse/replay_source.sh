#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
GP=${GP:-gp}
RAW=${1:-}
if [ -n "$RAW" ]; then RAW=$(realpath "$RAW"); fi
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
cp "$DIR/restore_source.py" "$DIR/source_only.gp" "$DIR/source_inverse.gp" "$WORK/"
cd "$WORK"
if [ -n "$RAW" ]; then
  python3 restore_source.py --raw "$RAW" --out trace26.gp
  python3 restore_source.py --raw "$RAW" --out trace30.gp --with-acquired
else
  python3 restore_source.py --out trace26.gp
  python3 restore_source.py --out trace30.gp --with-acquired
fi
TRACE_INPUT="$WORK/trace26.gp" "$GP" -q -f source_only.gp > source_26.log 2>&1
TRACE_INPUT="$WORK/trace30.gp" "$GP" -q -f source_only.gp > source_only.log 2>&1
TRACE_INPUT="$WORK/trace26.gp" "$GP" -q -f source_inverse.gp > source_inverse.log 2>&1
for f in source_26.log source_only.log source_inverse.log; do
  if grep -q '\*\*\*' "$f"; then cat "$f"; exit 1; fi
  cmp "$f" "$DIR/$f"
  echo "$f: byte-identical"
done
grep 'Recovered j list' source_inverse.log
