#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
GP=$(printenv GP || printf gp)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
run_gp() {
  "$GP" -fq -s 250000000 "$1" > "$2" 2>&1
  if grep -q '\*\*\*' "$2"; then cat "$2"; exit 1; fi
}
# Core arithmetic ranks and points.
for nm in rank_descent rank_points D516-orbit; do
  run_gp "$nm.gp" "$tmp/$nm.log"
  cmp "$nm.log" "$tmp/$nm.log"
done
# All exact local product-disc data, checked from regenerated reductions.
for p in 23 59 89 359 613; do
  sed "s/^p=23;/p=$p;/" chabautyD516-sieve.gp > "$tmp/mw-$p.gp"
  run_gp "$tmp/mw-$p.gp" "$tmp/mw-$p.log"
  grep -E '^p=|^GENBASE|^GENNONBASE|^SIEVEROW ' "$tmp/mw-$p.log" | cmp - "D516-coeff-$p.txt"
  python verify-local-pairs.py "$p" "$tmp/mw-$p.log"
  if [ "$p" = 23 ]; then cmp chabautyD516-sieve23.log "$tmp/mw-$p.log"; fi
done
# Stored rational-only source reduction sets (minimal primes).
for nm in D516-rational-sieve D516-rational-sieve2; do
  run_gp "$nm.gp" "$tmp/$nm.log"
  cmp "$nm.log" "$tmp/$nm.log"
done
# Coefficient-space calculations and independent p23 constraints.
python D516-coefficient-adaptive.py > "$tmp/adaptive.log"
cmp "$tmp/adaptive.log" D516-coefficient-adaptive.log
python D516-rational-coefficient.py > "$tmp/rational.log"
cmp "$tmp/rational.log" D516-rational-coefficient.log
python D516-23-logcoeff.py > "$tmp/logcoeff.log"
cmp "$tmp/logcoeff.log" D516-23-logcoeff.log
python D516-rational-23mixed.py > "$tmp/mixed.log"
cmp "$tmp/mixed.log" D516-rational-23mixed.log
python verify-final.py > "$tmp/final.log"
cmp "$tmp/final.log" verify-final.log
cat "$tmp/final.log"
tail -3 "$tmp/mixed.log"
echo 'All rank, local coverage, coefficient and final 2×23 constraints replayed.'
