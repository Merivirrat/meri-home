#!/usr/bin/env python3
"""Independent exact F2 verifier of derived Kummer-orbit data; no Hecke arrays."""
import json, functools, operator, math
from pathlib import Path
D=json.loads(Path('rank-bits.json').read_text())
def rank(rows):
    pivot={}
    for v in rows:
        while v:
            j=v.bit_length()-1
            if j in pivot:v^=pivot[j]
            else:pivot[j]=v;break
    return len(pivot)
def masks(n,d):return [i for i in range(1,1<<n) if i.bit_count()<=d]
def ev(v,ms):return sum(1<<i for i,m in enumerate(ms) if v&m==m)
def bx(a):return sum(int(x)<<i for i,x in enumerate(a))
counts={'ordinary':0,'invariant':0,'exterior':0}
for d in D:
    l,n,a,gs=d['label'],d['n'],d['a'],d['orbit_bits'];b=(n-a)//2;assert n==a+2*b
    assert all(len(g) in (1,3) and all(0<=v<2**n for v in g) for g in gs)
    ms2,ms3=masks(n,2),masks(n,3);d2,d3=len(ms2),len(ms3);vs=[v for g in gs for v in g]
    r2=rank(ev(v,ms2) for v in vs);r3=rank(ev(v,ms3) for v in vs)
    orb=[functools.reduce(operator.xor,(ev(v,ms3) for v in g),0) for g in gs]
    ri=rank(orb);di=a+math.comb(a,2)+math.comb(a,3)+(a+1)*b*b+2*math.comb(b,3)
    assert r2==d2
    if r3==d3:status='ordinary'
    elif ri==di:status='invariant'
    else:
        status='exterior';c=d['missing'];M=[bx(row) for row in c['action_matrix']];assert len(M)==n
        def act(v):return functools.reduce(operator.xor,(M[i] for i in range(n) if v>>i&1),0)
        assert all(act(act(act(v)))==v for v in range(1<<n))
        assert rank(M[i]^(1<<i) for i in range(n))==2*b
        for g in gs:
            v=g[0];assert g==([v] if len(g)==1 else sorted([v,act(v),act(act(v))]))
            if len(g)==1:assert act(v)==v
        eqs=[ev(v,ms3)^ev(act(v),ms3) for v in range(1<<n)]+[ev(v,ms3) for v in vs]
        assert rank(eqs)==d3-1 and ri==di-1
        f=bx(c['coefficients']);assert f and not any((f&r).bit_count()%2 for r in eqs)
        supp={m for i,m in enumerate(ms3) if m.bit_count()==3 and f>>i&1};assert supp
        pairs=[m for m in ms2 if m.bit_count()==2]
        rc=rank(sum(1<<j for j,m in enumerate(pairs) if not(m>>i&1) and m+(1<<i) in supp) for i in range(n))
        assert rc==c['contraction_rank'] and rc>3
        print(l,'contraction',rc)
    counts[status]+=1
    print(l,'quadratic',r2,'/',d2,'cubic',r3,'/',d3,'invariant',ri,'/',di,status)
assert counts=={'ordinary':25,'invariant':4,'exterior':6}
print('ALL',len(D),counts)
