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
P.add_argument("--manifest",default="bianchi-census-source-manifest.json")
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
G=[r for r in R if r["bc"]==r["cm"]==0]
if len(R)==180:
    assert len(G)==48
    for j in range(6):
        (out/f"bianchi-census-input-{j}.json").write_text(compact(R[30*j:30*(j+1)])+"\n")
    data=[[r["D"],r["label"],r["level"],ideal(r["ideal"]),r["aps"]] for r in G]
    (out/"bianchi-census-data.gp").write_text("data="+compact(data)+";\n")
    print("Restored 180 verified rows, 48 genuine arithmetic inputs.")
if len(R)==8 and all(r["D"]==915 for r in R) or len(R)==180:
    d=[r["aps"] for r in G if r["D"]==915]
    assert len(d)==8
    (out/"d915-data.gp").write_text("targets="+compact(d)+";\n")
    print("Restored 8 D915 targets with pinned traces.")
if len(R) in (12,180):
    d=[r for r in G if r["D"]==959 and (r["level"].split(".")[0]!="32" or r["suffix"] in ("c","d"))]
    assert len(d)==12
    data=[[r["D"],r["label"],r["level"],ideal(r["ideal"]),r["aps"]] for r in d]
    (out/"d959-data.gp").write_text("data="+compact(data)+";\n")
    print("Restored 12 D959 targets with pinned traces.")
if len(R)==180 or (len(R)==2 and all(r["D"]==183 for r in R)):
    d=[r for r in G if r["D"]==183 and r["level"]=="61.1" and r["suffix"] in ("d","g")]
    assert len(d)==2
    data=[[r["D"],r["label"],r["level"],ideal(r["ideal"]),r["aps"]] for r in d]
    (out/"d183d-data.gp").write_text("data="+compact(data)+";\n")
    print("Restored two D183 second-orbit targets with pinned traces.")
if len(R)==180 or (len(R)==4 and all(r["D"]==183 and r["level"]=="27.1" for r in R)):
    d=[r for r in G if r["D"]==183 and r["level"]=="27.1"]
    assert len(d)==4
    data=[[r["D"],r["label"],r["level"],ideal(r["ideal"]),r["aps"]] for r in d]
    (out/"d18327-data.gp").write_text("data="+compact(data)+";\n")
    print("Restored four D183 level27 targets with pinned traces.")
if len(R)==180 or (len(R)==4 and all(r["D"]==111 and r["level"]=="27.1" for r in R)):
    d=[r for r in G if r["D"]==111 and r["level"]=="27.1"]
    assert len(d)==4
    data=[[r["D"],r["label"],r["level"],ideal(r["ideal"]),r["aps"]] for r in d]
    (out/"d11127-data.gp").write_text("data="+compact(data)+";\n")
    print("Restored four D111 level27 targets with pinned traces.")
if len(R)==180 or (len(R)==8 and all(r["D"]==903 and r["level"]=="21.1" for r in R)):
    d=[r for r in G if r["D"]==903 and r["level"]=="21.1"]
    assert len(d)==8
    data=[[r["D"],r["label"],r["level"],ideal(r["ideal"]),r["aps"]] for r in d]
    (out/"d903-data.gp").write_text("data="+compact(data)+";\n")
    print("Restored eight D903 level21 targets with pinned traces.")
if len(R)==180 or (len(R)==4 and all(r["D"]==111 and r["level"]=="507.1" for r in R)):
    d=[r for r in G if r["D"]==111 and r["level"]=="507.1"]
    assert len(d)==4
    data=[[r["D"],r["label"],r["level"],ideal(r["ideal"]),r["aps"]] for r in d]
    (out/"d111507-data.gp").write_text("data="+compact(data)+";\n")
    print("Restored four D111 level507 targets with pinned traces.")
if len(R)==180 or (len(R)==2 and all(r["D"]==2159 for r in R)):
    d=[r for r in G if r["D"]==2159]
    assert len(d)==2
    data=[[r["D"],r["label"],r["level"],ideal(r["ideal"]),r["aps"]] for r in d]
    (out/"d2159-data.gp").write_text("data="+compact(data)+";\n")
    print("Restored two previously solved D2159 control targets with pinned traces.")
if len(R)==180 or (len(R)==4 and all(r["D"]==959 and r["level"].startswith("32.") for r in R)):
    d=[r for r in G if r["D"]==959 and r["level"].startswith("32.") and r["suffix"] in ("a","b")]
    assert len(d)==4
    data=[[r["D"],r["label"],r["level"],ideal(r["ideal"]),r["aps"]] for r in d]
    (out/"d959s3-data.gp").write_text("data="+compact(data)+";\n")
    print("Restored four D959 S3 targets with pinned traces.")
print("All retrieved source data are local generated inputs; do not commit them.")

