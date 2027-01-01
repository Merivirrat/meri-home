#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
B="$(realpath "$1")"; P="$B/usrroot/usr"; W="$B/newforms"
test "$(git -C "$B/progs" rev-parse HEAD)" = 76354437fef9effe08328441e8d09aab3a0388d4
export LD_LIBRARY_PATH="$P/lib/x86_64-linux-gnu" NF_DIR="$W"
python - "$HERE" "$B" <<'PY'
import os,json,subprocess,sys,urllib.request,hashlib
from pathlib import Path
here,B=map(Path,sys.argv[1:]);pin="73d00de01edf963b8ed144f0ac8a9f9460155a96"
for g in json.loads((here/"groups.json").read_text()):
 f=B/"newforms"/g["rel"].removeprefix("newform-data/");f.parent.mkdir(exist_ok=True)
 if not f.exists():f.write_bytes(urllib.request.urlopen(f"https://raw.githubusercontent.com/JohnCremona/bianchi-data/{pin}/"+g["rel"]).read())
 assert subprocess.check_output(["git","hash-object",str(f)],text=True).strip()==g["rawsha"]
 base=f"{g['D']}-{g['level']}"
 z="\n".join(map(str,[g["d"],25,g["level"],"0.0"]))+"\n"
 b=subprocess.run(["./nflist"],cwd=B/"progs",input=z.encode(),check=True,stdout=subprocess.PIPE).stdout
 assert hashlib.sha256(b"\n".join(sorted(set(b.splitlines())))+b"\n").hexdigest()==(here/(base+"-nflist.sha256")).read_text().strip()
 for extra in [False,True] if g["extra"] else [False]:
  qs=(g["extra"] if extra else [])+g["qs"]
  z="\n".join(map(str,[g["d"],0,g["level"],*qs,0,0]))+"\n"
  b=subprocess.run(["./moreap1"],cwd=B/"progs",input=z.encode(),check=True,stdout=subprocess.PIPE).stdout
  name=base+("-extra" if extra else "")+".log"
  def ap(v):return [s for s in v.splitlines() if s.startswith(b"ap for ")]
  assert ap(b)==ap((here/name).read_bytes())
  print("Native AP equality",name)
PY
python "$HERE/verify.py"
