#!/usr/bin/env python3
"""Audit the exact frozen v46 genuine 48-label scope against outcome manifests.
No upstream trace arrays are needed or distributed here.
"""
import json,pathlib,collections,hashlib
p=pathlib.Path(__file__).parent
source=json.loads((p.parent/"v46-residual-census-48-genuine"/"bianchi-census-source-manifest.json").read_text())
frozen={x["label"] for x in source if x["bc"]==0 and x["cm"]==0}
status0=set(json.loads((p.parent/"v46-residual-census-48-genuine"/"bianchi-census-exclusions.json").read_text())["status0"])
assert len(frozen)==48 and len(status0)==71 and frozen.isdisjoint(status0)
# Release identifiers as used in the project; final v54/control publication may
# be assigned a precise folder name by the repository maintainer.
groups=[
("d2159-control","v03/v04 + independent strict control replay","prior-project control; ordinary Livne rank14",2),
("d915","v47","published full newspace dimension and exact signed rows; no independent Hecke table recomputation",8),
("d959","v48","AHTW July2026 preprint-dependent local-augmented Livne rank14",12),
("d183d","v49","strict S3 Faltings–Serre; no AHTW or full dimension assumption",2),
("d18327","v50","strict S3 Faltings–Serre; no AHTW or full dimension assumption",4),
("d11127","v51","strict S3 Faltings–Serre; no AHTW or full dimension assumption",4),
("d903","v52","strict S3 Faltings–Serre; no AHTW or full dimension assumption",8),
("d111507","v53","strict S3 Faltings–Serre; no AHTW or full dimension assumption",4),
("d959s3","v54","strict S3 Faltings–Serre; no AHTW or full dimension assumption",4),
]
folders={
"d2159-control":"v54-D2159-prior-control",
"d915":"v47-D915-rational2-census-realization",
"d959":"v48-D959-local-augmented-Livne",
"d183d":"v49-D183-second-level61-orbit",
"d18327":"v50-D183-level27-additive-pruning",
"d11127":"v51-D111-level27-mixed-local-pruning",
"d903":"v52-D903-mixed-multiplicative-pruning",
"d111507":"v53-D111-level507-triple-collision",
"d959s3":"v54-D959-level32-S3-class-lift",
}
seen=set();out=[];counts=collections.Counter()
for name,release,method,n in groups:
    m=json.loads((p.parent/folders[name]/(name+"-source-manifest.json")).read_text())
    labels={x["label"] for x in m}
    assert len(labels)==n==len(m) and not seen&labels
    seen|=labels
    kind=("control" if name=="d2159-control" else
          "published-dimension" if name=="d915" else
          "AHTW-preprint" if name=="d959" else "strict-conventional")
    counts[kind]+=n
    for x in m:
        out.append(dict(label=x["label"],group=name,release=release,
                       category=kind,comparison=method,source_file=x["file"],
                       source_blob=x["sha"],source_line=x["line"],trace_count=x["trace_count"]))
    print(release,kind,n,sorted(labels))
assert seen==frozen
assert counts=={"control":2,"published-dimension":8,"AHTW-preprint":12,"strict-conventional":26}
assert seen.isdisjoint(status0)
print("PASS",len(seen),"labels exactly equal frozen 48; no duplicates, all disjoint from 71 status0")
print("counts",dict(counts))
print("canonical label-set SHA256",hashlib.sha256("\n".join(sorted(seen)).encode()).hexdigest())
(p/"bianchi-census-outcome.json").write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
