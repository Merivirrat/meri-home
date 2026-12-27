#!/usr/bin/env python3
import json,re,pathlib,collections
p=pathlib.Path(__file__).parent
M=json.loads((p/"bianchi-census-exclusions.json").read_text())
R=sum([json.loads((p/f"bianchi-census-input-{j}.json").read_text()) for j in range(6)],[])
assert len(R)==len({r["label"] for r in R})==180
import hashlib
manifest=json.loads((p/"bianchi-census-source-manifest.json").read_text())
assert len(manifest)==len(R)
for r,m in zip(R,manifest):
    assert all(r[k]==m[k] for k in ("D","level","suffix","label","ideal","bc","cm","sha","file","line"))
    assert len(r["aps"])==m["trace_count"]
    assert hashlib.sha256(json.dumps(r["aps"],separators=(",",":")).encode()).hexdigest()==m["trace_sha256"]
assert {r["label"] for r in R}==set(M["remaining"])
assert len(M["excluded"])==125 and len(M["status0"])==71
assert len(set(M["remaining"])|{r["label"] for r in M["excluded"]})==305
assert not set(M["remaining"])&set(M["status0"])
for r in R:
    assert re.fullmatch(r"[0-9a-f]{40}",r["sha"])
    assert r["line"]>=1 and re.fullmatch(r"newforms\.[0-9]+\.1-[0-9]+",r["file"])
    assert r["label"]==f'2.0.{r["D"]}.1-{r["level"]}-{r["suffix"]}'
    assert all(isinstance(a,int) for a in r["aps"])
G=[r for r in R if r["bc"]==r["cm"]==0]
assert len(G)==48
gp=next(s for s in (p/"bianchi-census-data.gp").read_text().splitlines() if s.startswith("data="))
D=json.loads(gp[5:-1])
def ideal(s):
    return re.sub(r"(\d)y",r"\1*y",s.replace("a","y").replace("(","[").replace(")","]"))
assert D==[[r["D"],r["label"],r["level"],ideal(r["ideal"]),r["aps"]] for r in G]
# Coarse finite-signature clusters only, never a quadratic-twist proof.
def primes(n):
    q=[]
    for x in range(2,n+1):
        if all(x%t for t in q if t*t<=x): q.append(x)
    return q
def plist(D,n):
    v=[]
    for p in primes(1000):
        rt=[a for a in range(p) if (a*a-a+(D+1)//4 if D%4 else a*a+D//4)%p==0]
        if rt:
            v.extend((p,(-a)%p,p,len(rt)) for a in rt)
        else: v.append((p*p,0,p,0))
    return sorted(v)[:n]
clusters={}
for r in G:
    tr=[a*a for a in r["aps"]]
    P=plist(r["D"],len(tr)+1)
    if P[len(tr)-1][2]==P[len(tr)][2]: tr.pop()
    co=tr[:]
    for i in range(len(co)-1):
        if P[i][3]==2 and P[i][2]==P[i+1][2]:
            co[i],co[i+1]=co[i+1],co[i]
    key=(r["D"],r["level"].split(".")[0],min(tuple(tr),tuple(co)))
    clusters.setdefault(key,[]).append(r["label"])
assert len(clusters)==11
print("INPUT CHECK: 180 rows, 48 genuine metadata rows, 11 finite signatures, 125 explicit exclusions.")
for labels in clusters.values(): print(labels)
# If logs available, check all 48 separately tested.
f=p/"bianchi-census-rays-all.log"
if f.exists():
    target=None;results={}
    for line in f.read_text().splitlines():
        if line.startswith("TARGET "):
            target=line.split()[1];results[target]={"s3":0,"c3":0,"local":[]}
        elif line.startswith("ERROR"):raise RuntimeError(line)
        elif line.startswith("S3chars"):results[target]["s3"]+=1
        elif line.startswith("S3 local"):results[target]["local"].append(line.startswith("S3 local [1,"))
        elif line.startswith("C3 "):assert line.endswith(", []]"),line
    assert set(results)=={r["label"] for r in G}
    assert sum(d["s3"]==1 for d in results.values())==26
    assert sum(d["s3"]==0 for d in results.values())==22
    assert all(all(d["local"]) and len(d["local"])==d["s3"] for d in results.values())
    print("RAY REPLAY CHECK: 26 unique S3, all local-compatible; 22 rational-2 conditional branch.")

