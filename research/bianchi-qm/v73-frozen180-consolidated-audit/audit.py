#!/usr/bin/env python3
"""Exact scope/metadata union audit, independent of raw source trace arrays.
This checks the label coverage and matches every metadata field including
Git blob and trace-vector hashes; it does not re-prove mathematical replays.
"""
from pathlib import Path
import json,collections,hashlib
P=Path(__file__).resolve().parent
def read(n):return json.loads((P/n).read_text())
def h(s):return hashlib.sha256("\n".join(sorted(s)).encode()).hexdigest()
M=read("frozen-source-manifest.json")
F={r["label"]:r for r in M}
assert len(M)==len(F)==180
E=read("frozen-exclusions.json")
excluded={r["label"]:r for r in E["excluded"]}
assert len(excluded)==len(E["excluded"])==125
assert set(F)==set(E["remaining"])
assert not set(excluded)&set(F)
assert len(set(excluded)|set(F))==305==E["explicit305"]
status0=set(E["status0"])
assert len(status0)==71 and not status0&set(F)
for r in F.values():
    assert set(r)=={"D","level","suffix","label","ideal","bc","cm","sha","file","line","trace_count","trace_sha256"}

out={}; releases=collections.Counter(); categories=collections.Counter()
def add(path,branch,release,method,kind="strict",control=False):
    rows=read(path)
    for r in rows:
        l=r["label"]
        assert l not in out and F[l]==r,(path,l)
        assert (branch=="genuine" and r["bc"]==r["cm"]==0 or
                branch=="rational-source" and abs(r["bc"])==1 and r["cm"]==0 or
                branch=="CM" and r["cm"]!=0 or
                branch=="coefficient-QM" and abs(r["bc"])>1 and r["cm"]==0)
        if callable(method):
            rr,mm,kk,cc=method(r)
        else:rr,mm,kk,cc=release,method,kind,control
        out[l]=dict(r,branch=branch,release=rr,comparison=mm,status=kk,prior_project_control=cc)
        releases[(branch,rr)]+=1;categories[(branch,kk)]+=1
    print(branch,release,len(rows),h(r["label"] for r in rows))
# All genuine input rows correspond to the exact 9 v54 subgroup manifests.
G=[
("d2159-control","v03/v04 + v54 control replay","ordinary Livne rank14","strict",True),
("d915","v47","published full newspace dimension4 at each level; signed rows","published-dimension",False),
("d183d","v49","S3 rank5", "strict",False),
("d18327","v50","S3 rank4", "strict",False),
("d11127","v51","S3 rank3", "strict",False),
("d903","v52","S3 rank6", "strict",False),
("d111507","v53","S3 rank5", "strict",False),
("d959s3","v54","S3 rank4", "strict",False),
]
for g,rel,m,k,c in G:add("manifests/genuine/"+g+".json","genuine",rel,m,k,c)
def d959(r):
    if r["level"] in {"16.1","16.5"}:
        assert r["suffix"] in {"a","c"}
        return "v48 + v60 supplement","independent two-prime principal outer-space rank", "strict",False
    assert r["level"] in {"32.2","32.5","64.1","64.7"}
    return "v48","local-augmented Livne rank14; AHTW arXiv:2607.11763v1", "AHTW-preprint",False
add("manifests/genuine/d959.json","genuine","v48 and v60",d959)
# All 78 rational-classical source forms, four from the special high-origin
# residual descent and 74 from the bounded initial table pass.
add("manifests/bc/high-origin.json","rational-source","v55","ordinary S3 rank3")
S=read("bc-status.json")
assert len(S["labels"])==74
BS={r["label"]:r for r in S["labels"]}
assert len(BS)==74
assert collections.Counter(r["method"] for r in BS.values())==S["summary"]
def bc(r):
    s=BS[r["label"]];m=s["method"]
    assert m in {"ordinary-S3","ordinary-Livne","principal-outer-space","candidate-only"}
    return "v59",m,("candidate-only" if m=="candidate-only" else "strict"),False
add("manifests/bc/batch.json","rational-source","v59",bc)
assert set(BS)=={l for l,r in out.items() if r["release"]=="v59"}
# Exact CM methods from v57 README and proof logs.
def cm(r):
    d=r["D"]
    if d in {1727,1991}:m="ordinary S3 rank2"
    elif d in {56,456}:m="ordinary Livne rank14"
    elif d in {1032,1608,776,959}:m="self-twist Livne + dihedral classification + exhaustive CM-twist orbit"
    elif d==616:m="independent two-prime principal rank + exact CM self-twist"
    else:raise AssertionError(r)
    return "v57",m,"strict",False
add("manifests/cm/batch.json","CM","v57",cm)
# All nine non-CM coefficient-field source groups, now with exact QM geometry.
Q=[
(91,"v60","QM6: strict cubic-restriction Livne; actual Hecke augmentation"),
(516,"v61","QM6: strict cubic-restriction Livne; actual Hecke augmentation"),
(680,"v62","QM10: strict ordinary Livne"),
(212,"v63","QM14: strict cubic-restriction Livne"),
(1187,"v64","QM14: strict cubic-restriction Livne; actual Hecke augmentation"),
(356,"v65","QM26: strict cubic-restriction Livne; actual Hecke augmentation"),
(1259,"v66","QM26: strict cubic-restriction Livne; actual Hecke augmentation"),
(1767,"v68","QM15: strict ordinary Livne; actual Hecke augmentation"),
(2315,"v72","QM38: strict cubic-restriction Livne; actual Hecke augmentation"),
]
for D,rel,method in Q:add(f"manifests/qm/D{D}.json","coefficient-QM",rel,method)
assert set(out)==set(F)
expect={("genuine","strict"):32,("genuine","published-dimension"):8,("genuine","AHTW-preprint"):8,
        ("rational-source","strict"):74,("rational-source","candidate-only"):4,("CM","strict"):20,
        ("coefficient-QM","strict"):34}
assert categories==expect,(categories,expect)
assert sum(r["prior_project_control"] for r in out.values())==2
assert all(r["status"]=="strict" for r in out.values() if r["prior_project_control"])
assert len([r for r in out.values() if r["status"]=="candidate-only"])==4
print("EXACT FROZEN UNION",len(out),h(out))
for (b,k),n in sorted(categories.items()):print(b,k,n)
print("TOTAL",dict(collections.Counter(r["status"] for r in out.values())))
print("PRIOR PROJECT CONTROLS",sorted(l for l,r in out.items() if r["prior_project_control"]))
print("EXCLUSIONS",len(excluded),h(excluded))
for reason,n in sorted(collections.Counter(r["reason"] for r in excluded.values()).items()):print(n,reason)
print("STATUS0 separate frozen prior-audit scope",len(status0),h(status0))
(P/"outcomes.json").write_text(json.dumps([out[l] for l in sorted(out)],ensure_ascii=False,indent=2)+"\n")
# A per-label exclusion is a *reason for not including it in this frozen
# experiment*, not an assertion that all excluded cases are solved.
groups=collections.defaultdict(list)
for l,r in excluded.items():groups[r["reason"]].append(l)
(P/"exclusion-scope.json").write_text(json.dumps({k:sorted(v) for k,v in sorted(groups.items())},ensure_ascii=False,indent=2)+"\n")
