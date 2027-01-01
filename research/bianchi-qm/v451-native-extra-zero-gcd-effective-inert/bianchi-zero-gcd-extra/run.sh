#!/usr/bin/env bash
set -euo pipefail
D=$1; level=$2; shift 2
R=$(realpath /tmp/v450-extra-root)
mkdir -p "$R/2.0.$D.1"
raw="newform-data/2.0.$D.1/$level"
sha=$(git -C /tmp/bianchi-source-pinned-v445 rev-parse "73d00de01edf963b8ed144f0ac8a9f9460155a96:$raw")
curl -fLSs --max-time 40 "https://raw.githubusercontent.com/JohnCremona/bianchi-data/73d00de01edf963b8ed144f0ac8a9f9460155a96/$raw" -o "$R/2.0.$D.1/$level"
test "$(git -C /tmp/bianchi-source-pinned-v445 hash-object "$R/2.0.$D.1/$level")" = "$sha"
echo "$raw $sha"
P=$(realpath tools-bianchi-2025/usrroot/usr)
B=$(realpath tools-bianchi-2025/progs)
export NF_DIR="$R" LD_LIBRARY_PATH="$P/lib/x86_64-linux-gnu"
cd "$B"
d=$D; if ((D%4==0)); then d=$((D/4)); fi
{ printf '%s\n0\n%s\n' "$d" "$level"; printf '%s\n' "$@"; printf '0\n0.0\n'; } | ./moreap1
