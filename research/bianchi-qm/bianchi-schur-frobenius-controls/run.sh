#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
gp="${1:-gp}"
D=bianchi-schur-frobenius-controls
rm -f "$D/data.gp" "$D/unified-data.gp" "$D/scan.log" "$D/unified.log"
"$gp" -fq -s 2000000000 "$D/scan.gp" | tee "$D/scan.log"
"$gp" -fq -s 2000000000 "$D/unified.gp" | tee "$D/unified.log"
