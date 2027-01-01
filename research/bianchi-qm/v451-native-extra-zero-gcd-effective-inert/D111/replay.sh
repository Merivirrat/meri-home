#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
B="$(realpath "$1")"; P="$B/usrroot/usr"; W="$B/newforms"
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
printf '111\n0\n144.1\n211\n223\n0\n144.5\n211\n223\n0\n441.1\n211\n223\n0\n441.3\n211\n223\n0\n0\n' | ./moreap1 > "$B/D111-witness.log"
grep -E '^ap for P(211|223)' "$B/D111-witness.log" > "$B/D111-witness.ap"
grep -E '^ap for P(211|223)' "$HERE/moreap.log" > "$B/D111-witness.expected"
cmp "$B/D111-witness.ap" "$B/D111-witness.expected"
printf '111\n25\n144.1\n144.5\n441.1\n441.3\n0.0\n' | ./nflist > "$B/D111-nflist.log"
LC_ALL=C sort "$B/D111-nflist.log" | sha256sum | cut -d' ' -f1 > "$B/D111-nflist.sha256"
cmp "$B/D111-nflist.sha256" "$HERE/nflist.sha256"
python "$HERE/verify.py"
