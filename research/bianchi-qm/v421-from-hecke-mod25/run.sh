#!/usr/bin/env bash
set -euo pipefail
D=bianchi-from-hecke-mod25
GP=$(realpath "${GP:-tools-pari/installed/usr/bin/gp}")
run_gp() {
  "$GP" -fq -s 1500000000 "$D/$1.gp" > "$D/$1.log" 2>&1
  ! grep -q '\*\*\*' "$D/$1.log"
}
rm -f "$D"/{source-signed,reference-data,field-E2-data,recovered,family-E2-data,candidates,constructed}.gp "$D/sieve.txt"
run_gp make-source
grep -q 'SOURCE target E1 input 412' "$D/make-source.log"
run_gp reference
grep -q 'PASS two actual source-only' "$D/reference.log"
run_gp field-E2
grep -q 'PASS source-only reference x-field' "$D/field-E2.log"
run_gp recover
grep -q 'BLIND TRACE RECOVERY PASS' "$D/recover.log"
run_gp family-E2
grep -q 'PASS source-only direct family' "$D/family-E2.log"
run_gp sieve
grep -q 'PASS 34 exact sieve tables' "$D/sieve.log"
EXE=$(mktemp)
trap 'rm -f "$EXE"' EXIT
g++ -O3 -std=c++17 "$D/sieve.cpp" -o "$EXE"
"$EXE" 32 > "$D/search32.log" 2>&1
grep -q 'H=32 tested=8224656 survivors=0' "$D/search32.log"
"$EXE" 64 > "$D/search64.log" 2>&1
grep -q 'H=64 tested=127666992 survivors=1' "$D/search64.log"
run_gp check-candidate
grep -q 'PASS exact Kummer and source-only' "$D/check-candidate.log"
run_gp posthoc
grep -q 'PASS constructed curve K-isomorphic' "$D/posthoc.log"
echo 'PASS complete source-only D3 mod25 end-to-end inversion'
