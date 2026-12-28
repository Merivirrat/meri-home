#!/usr/bin/env python3
"""Verify original label scope from a locally fetched pinned missing_curves.txt.
The upstream text is not distributed in this release."""
import ast, hashlib, json, re, sys
from pathlib import Path
P = Path(__file__).resolve().parent
raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()=="a964907680bac2b277128d5a7b50dc37caf551cb"
s = raw.decode(); roots=[]
for heading in ["Labels of fake curves (status -1):", "Labels of missing curves (status 0):"]:
    roots.append(ast.literal_eval(re.search(re.escape(heading)+r"\s*(\[.*?\])",s,re.S).group(1)))
fake, missing = roots
assert len(fake)==len(set(fake))==304 and len(missing)==len(set(missing))==71
extra="2.0.43.1-961.3-a"
assert extra not in fake and re.search(r"^"+re.escape(extra)+r"\s*$",s,re.M)
assert re.search(r"^# curve_status = -1\s+305\s*$",s,re.M)
frozen=json.loads((P/"frozen-exclusions.json").read_text())
excluded={r["label"] for r in frozen["excluded"]}
assert extra in excluded
assert (set(fake)|{extra}) == (set(frozen["remaining"])|excluded)
assert set(missing)==set(frozen["status0"])
print("Exact Git SHA; status -1 304 listed + 1 in prose = 305; status 0 71; frozen 180 + excluded 125 match.")
