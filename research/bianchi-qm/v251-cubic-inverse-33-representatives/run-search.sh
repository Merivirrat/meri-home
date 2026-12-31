#!/bin/bash
set -euo pipefail
python prepare.py "$1"
g++ -O3 -std=c++17 multi-invert.cpp -o multi-invert
for f in allowed-*.txt; do
  out="res-${f#allowed-}"
  ./multi-invert "$f" 256 256 > "$out"
  if ! grep -q '^SURVIVOR ' "$out"; then
    ./multi-invert "$f" 512 512 > "big-$out"
    if ! grep -q '^SURVIVOR ' "big-$out"; then
      ./multi-invert "$f" 2048 2048 > "huge-$out"
    fi
  fi
done
python assemble.py "$1"
"${GP:-gp}" -fq twist-inverse.gp > twist-inverse.log 2>&1
{ printf 'R=['; grep '^\["PASS"' twist-inverse.log | sed 's/$/,/' | tr -d '\n'; printf '[]]; R=R[1..#R-1];\n'; } > recovered.gp
test "$(grep -c '^\["PASS"' twist-inverse.log)" = 36
"${GP:-gp}" -fq verify-maps.gp > verify-maps.log 2>&1
test "$(grep -c '^\["MAP STRICT"' verify-maps.log)" = 36
