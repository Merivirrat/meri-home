#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
GP=${GP:-gp}
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT HUP INT TERM
cp "$DIR"/*.gp "$DIR"/check_level3.py "$WORK/"
cd "$WORK"
for script in sign cubic geometry_field unit_inverse; do
    "$GP" -q -f "$script.gp" > "$script.full.log" 2>&1
    if grep -q '\*\*\*' "$script.full.log"; then cat "$script.full.log"; exit 1; fi
    if [ "$script" = unit_inverse ]; then
        sed -n '/Unit radius /,$p' "$script.full.log" > "$script.log"
    else
        cp "$script.full.log" "$script.log"
    fi
    cmp "$script.log" "$DIR/$script.log"
    echo "$script.log: byte-identical"
done
python3 check_level3.py > level3.log
cmp level3.log "$DIR/level3.log"
cmp level3.csv "$DIR/level3.csv"
echo "level3.log and level3.csv: byte-identical"
