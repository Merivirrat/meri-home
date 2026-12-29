"""Diagonal-only exact 2-primary sieve via all prime-degree-one F places.
Uses the descended φ_m itself, so the anti-trace coefficients are halved.
"""
from pathlib import Path
from ast import literal_eval
from itertools import product
import json,re
base=Path(__file__).parent
exec((base/'D516-coefficient-adaptive.py').read_text().split('surv=None;maps={}')[0])
data=json.loads((base/'D516-coeff-survivors.json').read_text())
M=data['modulus'];assert M==128
surv={tuple(c) for c in data['classes']}
diag,_,_=process(23,M,surv)
orig={}
for pair,cc in diag.items():
    if pair[0]!=pair[1]:continue
    for c in cc:
        if c[:3]!=(0,0,0) or c[5:]!=(0,0):continue
        assert c[3]%2==0 and c[4]%2==0
        for t1,t2 in product(range(2),repeat=2):
            phi=(c[3]//2,c[4]//2,t1,t2)
            orig.setdefault(phi,set()).add(pair)
modulus=M//2
active=set(orig)
print("initial φ coefficient classes",len(active),"mod",modulus,"diagonal pairs",len(set().union(*(orig[c] for c in active))))
def place(data,active):
    p,h,d,card,gens,targets=data
    def point(q): return None if q==[0] else tuple(q)
    def add(P,Q):
        if P is None:return Q
        if Q is None:return P
        x,y=P;u,v=Q
        if x==u:
            if (y+v)%p==0:return None
            assert y==v
            m=(3*x*x+4*d*x-3*d*d)*pow(2*y,-1,p)%p
        else:m=(v-y)*pow(u-x,-1,p)%p
        xx=(m*m-2*d-x-u)%p;yy=(m*(x-xx)-y)%p
        assert (yy*yy-xx*(xx-d)*(xx+3*d))%p==0
        return xx,yy
    def mul(A,n):
        R=None
        while n:
            if n&1:R=add(R,A)
            n//=2;A=add(A,A)
        return R
    odd=card//2**val2(card)
    G=[mul(point(g),odd) for g in gens]
    T={mul(point(q),odd) for q in targets}
    # group-order and generator check
    for q in G+list(T):assert mul(q,2**val2(card)) is None
    keep=set()
    for c in active:
        q=None
        for g,k in zip(G,c):q=add(q,mul(g,k))
        if q in T:keep.add(c)
    return keep
for line in (base/'D516-rational-sieve.log').read_text().splitlines():
    if not line.startswith("PLACE "): continue
    d=literal_eval(line[6:]);p,h,dd,card,gens,targets=d
    need=2**val2(card)
    if need>modulus:
        old=modulus;modulus=need
        active={(c[0]+i*old,c[1]+j*old,c[2],c[3]) for c in active for i,j in product(range(modulus//old),repeat=2)}
        print("lift modulus",modulus,"classes",len(active))
    oldlen=len(active);active=place(d,active)
    if len(active)!=oldlen:
        rps=set().union(*(orig[(c[0]%(M//2),c[1]%(M//2),c[2],c[3])] for c in active))
        print("p",p,"classes",len(active),"pairs",len(rps))
        assert active
rps=set().union(*(orig[(c[0]%(M//2),c[1]%(M//2),c[2],c[3])] for c in active))
print("final",len(active),modulus,"diagonal residue pairs",sorted(rps))
def place2(data,active):
    p,G,d,card,gens,targets=data
    g0,g1,_=G;d=tuple(d);zero=(0,0)
    def fa(a,b):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
    def fn(a):return((-a[0])%p,(-a[1])%p)
    def fs(a,b):return fa(a,fn(b))
    def fm(a,b):return ((a[0]*b[0]-g0*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0]-g1*a[1]*b[1])%p)
    def fi(a):
        ac=((a[0]-g1*a[1])%p,(-a[1])%p)
        n=fm(a,ac);assert n[1]==0 and n[0]
        k=pow(n[0],-1,p);return(k*ac[0]%p,k*ac[1]%p)
    def fd(a,b):return fm(a,fi(b))
    def sc(k,a):return(k*a[0]%p,k*a[1]%p)
    def pt(q):return None if q==[0] else tuple(tuple(x) for x in q)
    def add(P,Q):
        if P is None:return Q
        if Q is None:return P
        x,y=P;u,v=Q
        if x==u:
            if fa(y,v)==zero:return None
            assert y==v
            m=fd(fs(fa(sc(3,fm(x,x)),sc(4,fm(d,x))),sc(3,fm(d,d))),sc(2,y))
        else:m=fd(fs(v,y),fs(u,x))
        xx=fs(fs(fs(fm(m,m),sc(2,d)),x),u);yy=fs(fm(m,fs(x,xx)),y)
        assert fm(yy,yy)==fm(xx,fm(fs(xx,d),fa(xx,sc(3,d))))
        return xx,yy
    def mul(A,n):
        R=None
        while n:
            if n&1:R=add(R,A)
            n//=2;A=add(A,A)
        return R
    odd=card//min(1024,2**val2(card))
    gs=[mul(pt(g),odd) for g in gens];T={mul(pt(q),odd) for q in targets}
    for q in gs+list(T):assert mul(q,2**val2(card)) is None
    tables=[]
    for i,g in enumerate(gs):
        table=[None]
        for k in range(1,modulus if i<2 else 2):table.append(add(table[-1],g))
        tables.append(table)
    keep=set()
    for c in active:
        q=None
        for table,k in zip(tables,c):q=add(q,table[k])
        if q in T:keep.add(c)
    return keep
for line in (base/'D516-rational-sieve2.log').read_text().splitlines():
    if not line.startswith("PLACE2 "): continue
    d=literal_eval(line[7:]);p,G,dd,card,gens,targets=d
    need=min(1024,2**val2(card))
    if need>modulus:
        old=modulus;modulus=need
        active={(c[0]+i*old,c[1]+j*old,c[2],c[3]) for c in active for i,j in product(range(modulus//old),repeat=2)}
        print("degree2 lift modulus",modulus,"classes",len(active))
    oldlen=len(active);active=place2(d,active)
    if len(active)!=oldlen:
        rps=set().union(*(orig[(c[0]%(M//2),c[1]%(M//2),c[2],c[3])] for c in active))
        print("degree2 p",p,"classes",len(active),"pairs",len(rps),sorted(rps));assert active
        if len(rps)==2:break
rps=set().union(*(orig[(c[0]%(M//2),c[1]%(M//2),c[2],c[3])] for c in active))
print("FINAL DEGREE2",len(active),"mod",modulus,"diagonal residue pairs",sorted(rps))
(base/'D516-rational-active.json').write_text(json.dumps({'modulus':modulus,'classes':sorted(active),'orig':[[list(c),sorted(v)] for c,v in orig.items()]}))
