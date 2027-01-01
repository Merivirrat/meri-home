#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
SRC="$(pwd)"
W="${1:-$SRC/native-build}"
mkdir -p "$W/debs" "$W/usrroot" "$W/newforms/2.0.376.1"
W="$(realpath "$W")"
while read -r p; do
 f="$W/debs/$(basename "$p")"
 if [ ! -f "$f" ]; then
   curl --max-time 120 -LfsS "https://deb.debian.org/debian/pool/main/$p" -o "$f"
 fi
done < build-packages.txt
(cd "$W/debs" && sha256sum -c "$SRC/build-packages.sha256")
for f in "$W"/debs/*.deb; do dpkg-deb -x "$f" "$W/usrroot"; done
if [ ! -d "$W/progs/.git" ]; then
 git clone --no-checkout --filter=blob:none https://github.com/JohnCremona/bianchi-progs.git "$W/progs"
fi
git -C "$W/progs" checkout 76354437fef9effe08328441e8d09aab3a0388d4
RAW="$W/newforms/2.0.376.1/81.1"
if [ ! -f "$RAW" ]; then
 curl --max-time 120 -LfsS https://raw.githubusercontent.com/JohnCremona/bianchi-data/73d00de01edf963b8ed144f0ac8a9f9460155a96/newform-data/2.0.376.1/81.1 -o "$RAW"
fi
test "$(git hash-object "$RAW")" = c95d7f14cc5a9f54fda3361eb4246094a4c5b219
cd "$W/progs"
P="$W/usrroot/usr"
printf 'ECLIB_BASE=%s\nUSE_BOOST=0\n' "$P" > Makefile.local
export LD_LIBRARY_PATH="$P/lib/x86_64-linux-gnu"
export NF_DIR="$W/newforms"
make -j2 moreap1 nflist CFLAGS="-c -O2 -fPIC -D FLINT -I$P/include -I$P/include/x86_64-linux-gnu" LFLAGS="-L$P/lib/x86_64-linux-gnu -Wl,-rpath,$P/lib/x86_64-linux-gnu -lpari -lflint -lgmp -lec -lntl -lstdc++"
printf '94\n25\n81.1\n0.0\n' | ./nflist > "$W/D376-nflist.log"
sha256sum "$W/D376-nflist.log" | cut -d' ' -f1 > "$W/nflist.sha256"
cut -d' ' -f1 "$SRC/D376-nflist.sha256" > "$W/nflist.expected"
cmp "$W/nflist.sha256" "$W/nflist.expected"
printf '94\n0\n81.1\n89\n103\n191\n241\n0\n0\n' | ./moreap1 2>&1 | tee "$W/D376-moreap.log"
grep '^ap for' "$W/D376-moreap.log" > "$W/ap.out"
grep '^ap for' "$SRC/D376-moreap.log" > "$W/ap.expected"
cmp "$W/ap.out" "$W/ap.expected"
