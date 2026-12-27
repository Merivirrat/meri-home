#!/usr/bin/env python3
"""Restore *local only* arithmetic inputs from pinned public Git blobs.

No bulk upstream Hecke arrays are distributed here. The manifest includes
labels, blob object IDs, exact row indices, trace counts and SHA-256 digests.
The script retrieves each public blob, verifies its Git object SHA-1, checks
every row and generates temporary local data files. Do not commit the
generated files: their upstream licence was not established.

Usage:
  python3 restore-input.py [--manifest bianchi-census-source-manifest.json]
      [--outdir .] [--blob-dir PATH]
The optional blob directory may contain raw Git blob bytes under SHA filenames.
"""
import argparse,base64,hashlib,json,pathlib,re,time,urllib.request,urllib.error,concurrent.futures
P=argparse.ArgumentParser()
P.add_argument("--manifest",default="source-manifest.json")
P.add_argument("--outdir",default=".")
P.add_argument("--blob-dir",type=pathlib.Path,default=None)
a=P.parse_args();out=pathlib.Path(a.outdir);out.mkdir(parents=True,exist_ok=True)
M=json.loads(pathlib.Path(a.manifest).read_text())
def compact(x):return json.dumps(x,separators=(",",":"))
def blobsha(b):return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def request(url):
    req=urllib.request.Request(url,headers={"User-Agent":"Bianchi-residual-census-reproducibility","Accept":"application/vnd.github+json"})
    with urllib.request.urlopen(req,timeout=60) as r:return r.read()
cache={}
def getblob(m):
    sha=m["sha"]
    if sha in cache:return cache[sha]
    raw=None
    if a.blob_dir is not None:
        for path in [a.blob_dir/sha,a.blob_dir/m["file"]]:
            if path.exists():raw=path.read_bytes();break
    if raw is None:
        # Commit pin locates the raw byte file without requiring API quota.
        # The independent blob hash below remains the authoritative integrity check.
        commit="73d00de01edf963b8ed144f0ac8a9f9460155a96"
        try:
            raw=request(f"https://raw.githubusercontent.com/JohnCremona/bianchi-data/{commit}/newforms/{m['file']}")
            if blobsha(raw)!=sha: raw=None
        except urllib.error.HTTPError:
            raw=None
    if raw is None:
        obj=json.loads(request(f"https://api.github.com/repos/JohnCremona/bianchi-data/git/blobs/{sha}"))
        assert obj["sha"]==sha and obj["encoding"]=="base64"
        raw=base64.b64decode(obj["content"])
    assert blobsha(raw)==sha,("Git blob SHA mismatch",m["file"],sha)
    lines=raw.decode("utf-8").splitlines()
    cache[sha]=lines
    print("verified blob",sha,m["file"],"lines",len(lines))
    return lines
# Fetch one copy per blob; four requests at a time, each independently verified.
unique={m["sha"]:m for m in M}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(getblob,unique.values()))
R=[]
for m in M:
    lines=getblob(m)
    line=lines[m["line"]-1]
    match=re.fullmatch(r"(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\d+)\s+(-?\d+)\s+(-?\d+)\s+(.*?)\s+(\[[^\]]+\])\s*",line)
    assert match,("row parse failure",m["label"])
    base,lev,suffix,ideal,wt,bc,cm,_,tr=match.groups()
    assert f"{base}-{lev}-{suffix}"==m["label"]
    assert wt=="2" and int(bc)==m["bc"] and int(cm)==m["cm"] and ideal==m["ideal"]
    aps=json.loads(tr)
    assert len(aps)==m["trace_count"] and all(isinstance(x,int) for x in aps)
    assert hashlib.sha256(compact(aps).encode()).hexdigest()==m["trace_sha256"]
    # Preserve exact metadata fields in the original private input order.
    r={k:m[k] for k in ("D","level","suffix","label","ideal","bc","cm")}
    r["aps"]=aps
    r.update({k:m[k] for k in ("sha","file","line")})
    R.append(r)
def ideal(s):
    return re.sub(r"(\d)y",r"\1*y",s.replace("a","y").replace("(","[").replace(")","]"))


assert len(R)==20
(out/"private-source.json").write_text(compact(R)+"\n")
G=json.loads(pathlib.Path("models.json").read_text())
rr={r["label"]:r for r in R}
assert set(rr)=={v["label"] for v in G}
gp=[[v["D"],v["label"],v["classical"],v["A"],v["delta"],v["ideal"],rr[v["label"]]["aps"],v["cm"]] for v in G]
(out/"models-data.gp").write_text("allmodels="+compact(gp)+";\n")
DD={}
for r in R:DD.setdefault((r["D"],r["level"],tuple(v%2 for v in r["aps"])),[]).append(r)
rows=[]
for l in DD.values():
    r=l[0]
    rows.append([r["D"],r["label"],r["level"],ideal(r["ideal"]),r["aps"],[s["label"] for s in l]])
(out/"rays-data.gp").write_text("data="+compact(rows)+";\n")
print("Restored 20 exact public source rows (local only).")

# The exact exhaustive twist ambiguity solver uses the fixed CM origins.
AA={-2:[2304,"CM(-8)",[0,0,0,-30,56]],-7:[49,"CM(-7)",[1,-1,0,-2,-1]],-11:[121,"CM(-11)",[0,-1,1,-7,10]]}
DD={}
for r in R:DD.setdefault((r["D"],r["cm"]),[]).append([r["label"],ideal(r["ideal"]),r["aps"]])
d=[[D,rows,[AA[cm]]] for (D,cm),rows in DD.items()]
(out/"twist-data.gp").write_text("data="+compact(d)+";\n")
