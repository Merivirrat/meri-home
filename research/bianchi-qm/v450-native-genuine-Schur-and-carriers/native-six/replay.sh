#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
# BUILD path created using the independently pinned D376 build-moreap.sh.
B="$(realpath "$1")"
P="$B/usrroot/usr"; W="$B/newforms"
while read -r sha rel; do
 f="$W/${rel#newform-data/}"; mkdir -p "$(dirname "$f")"
 if [ ! -f "$f" ]; then
  curl -LfsS "https://raw.githubusercontent.com/JohnCremona/bianchi-data/73d00de01edf963b8ed144f0ac8a9f9460155a96/$rel" -o "$f"
 fi
 test "$(git hash-object "$f")" = "$sha"
done < "$HERE/raw-manifest.tsv"
test "$(git -C "$B/progs" rev-parse HEAD)" = 76354437fef9effe08328441e8d09aab3a0388d4
export LD_LIBRARY_PATH="$P/lib/x86_64-linux-gnu" NF_DIR="$W"
cd "$B/progs"
printf '547\n0\n64.1\n139\n0\n0\n' | ./moreap1 > "$B/D547-witness.log"
printf '643\n0\n1.1\n191\n0\n81.1\n191\n0\n0\n' | ./moreap1 > "$B/D643-witness.log"
for D in 547 643; do
 grep -E '^ap for P(139|191)' "$B/D$D-witness.log" > "$B/D$D-witness.ap"
 grep -E '^ap for P(139|191)' "$HERE/D$D-moreap.log" > "$B/D$D-witness.expected"
 cmp "$B/D$D-witness.ap" "$B/D$D-witness.expected"
done
python "$HERE/verify.py"
