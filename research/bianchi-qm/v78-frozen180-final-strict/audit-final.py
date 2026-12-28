#!/usr/bin/env python3
"""Exact 180-label proof-status union after the D952/D915/D959 supplements.
No upstream trace arrays. Scope/provenance audit, not a new theorem.
"""
import json,pathlib,collections,hashlib
P=pathlib.Path(__file__).resolve().parent
def read(x):return json.loads((P/x).read_text())
F=read('frozen-source-manifest.json');f={r['label']:r for r in F}
A=read('v73-outcomes.json');a={r['label']:r for r in A}
assert len(F)==len(f)==len(A)==len(a)==180 and set(f)==set(a)
for l,r in f.items():
 assert all(a[l][k]==v for k,v in r.items())
assert collections.Counter(r['status'] for r in A)=={'strict':160,'candidate-only':4,'published-dimension':8,'AHTW-preprint':8}
seen=set()
for prefix,old,n,rel,method in [
 ('d952','candidate-only',4,'v74','two-prime raw hybrid exact rank one'),
 ('d915','published-dimension',8,'v76','two-prime raw hybrid + projected exact rank one'),
 ('d959','AHTW-preprint',8,'v77','raw hybrid + projected exact rank one in both level groups')]:
 M=read(prefix+'-source-manifest.json')
 assert len(M)==n
 for r in M:
  l=r['label'];assert l not in seen and f[l]==r and a[l]['status']==old;seen.add(l)
  a[l]['previous_status']=old
  a[l]['release']=a[l]['release']+' + '+rel
  a[l]['status']='strict'
  a[l]['comparison']=method
 print('SUPPLEMENT',rel,prefix,n,old,'-> strict')
assert len(seen)==20 and all(r['status']=='strict' for r in a.values())
assert sum(r['prior_project_control'] for r in a.values())==2
assert collections.Counter(r['branch'] for r in a.values())=={'genuine':48,'rational-source':78,'CM':20,'coefficient-QM':34}
E=read('frozen-exclusions.json')
ex={r['label'] for r in E['excluded']}
assert len(ex)==125 and not ex&set(a) and len(ex|set(a))==305
assert set(a)==set(E['remaining']) and len(set(E['status0']))==71 and not set(E['status0'])&set(a)
print('FINAL',len(a),'strict; two previous-project controls, 178 other frozen labels')
print('BRANCHES',dict(collections.Counter(r['branch'] for r in a.values())))
print('SCOPE SHA256',hashlib.sha256('\n'.join(sorted(a)).encode()).hexdigest())
print('EXCLUSIONS',len(ex),'and separate status0',len(E['status0']))
(P/'final-outcomes.json').write_text(json.dumps([a[l] for l in sorted(a)],ensure_ascii=False,indent=2)+'\n')
