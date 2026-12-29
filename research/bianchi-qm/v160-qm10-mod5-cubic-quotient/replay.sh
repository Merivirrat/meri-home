#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
RAW=${1:-}; GP=${GP:-gp}; if [ -n "$RAW" ]; then RAW=$(realpath "$RAW"); fi
WORK=$(mktemp -d); trap 'rm -rf "$WORK"' EXIT HUP INT TERM
cp "$DIR"/*.py "$DIR"/*.gp "$WORK/"
cd "$WORK"
if [ -n "$RAW" ]; then python3 restore_source.py --raw "$RAW" --out local-input.gp; else python3 restore_source.py --out local-input.gp; fi
for script in test ranks rational_points; do
 TRACE_INPUT=local-input.gp "$GP" -q -f "$script.gp" > "$script.log" 2>&1
 if grep -q '\*\*\*' "$script.log"; then cat "$script.log"; exit 1; fi
 cmp "$script.log" "$DIR/$script.log"
 echo "$script.log: byte-identical"
done
