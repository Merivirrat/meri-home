#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
GP=${GP:-gp}
RAW=${1:-}
if [ -n "$RAW" ]; then RAW=$(realpath "$RAW"); fi
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
cp "$DIR"/restore_source.py "$DIR"/extract.gp "$DIR"/all_inverse.gp "$DIR"/separate.gp "$DIR"/exact_inverse.gp "$DIR"/field_replay.gp "$DIR"/field_audit.gp "$DIR"/mestre2.gp "$DIR"/geometry2.gp "$DIR"/twist_match2.gp "$DIR"/invariants_check.py "$WORK/"
cd "$WORK"
if [ -n "$RAW" ]; then python3 restore_source.py --raw "$RAW" --out .; else python3 restore_source.py --out .; fi
check() {
  if grep -q '\*\*\*' "$1"; then cat "$1"; exit 1; fi
  cmp "$1" "$DIR/$1"
  echo "$1: byte-identical"
}
for i in 7 8 9 10 11 12; do
  TRACE_INPUT="local-input-$i.gp" "$GP" -q -f extract.gp > "row$i.log" 2>&1
  check "row$i.log"
done
for b in 1 2; do
  TRACE_INPUT=local-input-7.gp RADIUS=$b "$GP" -q -f all_inverse.gp > "all$b.log" 2>&1
  check "all$b.log"
done
for script in separate exact_inverse field_replay field_audit; do
  TRACE_INPUT=local-input-7.gp RADIUS=2 "$GP" -q -f "$script.gp" > "$script.log" 2>&1
  check "$script.log"
done
TRACE_INPUT=local-input-7.gp "$GP" -q -f twist_match2.gp > twist2row7.log 2>&1
check twist2row7.log
python3 invariants_check.py > invariants.log
cmp invariants.log "$DIR/invariants.log"
echo "invariants.log: byte-identical"
