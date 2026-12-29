"""Mordell-Weil 2-primary coefficient sieve after restriction-of-scalars Chabauty.
Uses only odd-index subgroups over cubic F, not a claimed saturated full basis.
"""
from pathlib import Path
from ast import literal_eval
from itertools import product
from collections import defaultdict, Counter
import re,sys,json
base=Path(__file__).parent
primes=[int(x) for x in sys.argv[1:]] or [23,59,89,359,613]
modulus=32
def val2(n):
    k=0
    while n%2==0: k+=1;n//=2
    return k
def lcm(a,b):
    from math import gcd
    return a*b//gcd(a,b)
def process(p,modulus,active=None):
    lines=(base/f"D516-coeff-{p}.txt").read_text().splitlines()
    m=re.match(r"p=(\d+) w=(\d+) z=(\[.*?\]) M=(\[.*?\])",lines[0])
    assert int(m.group(1))==p
    zs,Ms=literal_eval(m.group(3)),literal_eval(m.group(4))
    odd=1
    for M in Ms:
        assert 2**val2(M)<=modulus
        odd=lcm(odd,M//2**val2(M))
    def point(q):
        if q==[0]:return None
        x,y=q;return (x%p,y%p)
    def key(q): return tuple((0,) if x is None else x for x in q)
    def triple(Q):return tuple(point(q) for q in Q)
    def add(P,Q,z):
        if P is None:return Q
        if Q is None:return P
        x,y=P;u,v=Q
        if x==u:
            if (y+v)%p==0:return None
            assert y==v
            m=(3*x*x+4*z*x-3*z*z)*pow(2*y,-1,p)%p
        else:m=(v-y)*pow(u-x,-1,p)%p
        xx=(m*m-2*z-x-u)%p
        yy=(m*(x-xx)-y)%p
        assert (yy*yy-xx*(xx-z)*(xx+3*z))%p==0
        return xx,yy
    def tadd(A,B):return tuple(add(a,b,z) for a,b,z in zip(A,B,zs))
    zero=(None,None,None)
    def tmul(A,n):
        R=zero
        while n:
            if n&1:R=tadd(R,A)
            n//=2
            A=tadd(A,A)
        return R
    def powers(g,n):
        R=[zero]
        for i in range(1,n):R.append(tadd(R[-1],g))
        return R
    G={};rows=[]
    for ln in lines[1:]:
        if ln.startswith("GENBASE "):G["b"]=[triple(g) for g in literal_eval(ln[8:])]
        elif ln.startswith("GENNONBASE "):G["n"]=[triple(g) for g in literal_eval(ln[11:])]
        elif ln.startswith("SIEVEROW "):rows.append(literal_eval(ln[9:]))
    assert len(G["b"])==3 and len(G["n"])==4
    def coeffmap(gs,bounds):
        A=[powers(tmul(g,odd),n) for g,n in zip(gs,bounds)]
        out=defaultdict(list)
        for c in product(*(range(n) for n in bounds)):
            r=zero
            for a,i in zip(A,c):r=tadd(r,a[i])
            out[key(r)].append(c)
        return out
    if active is None:
        BM=coeffmap(G["b"],[modulus,2,4]);NM=coeffmap(G["n"],[modulus,modulus,2,2])
        Bmap={}; allc=set()
        for r in rows:
            ca,cb=key(triple(r[3])),key(triple(r[4]))
            assert ca in BM and cb in NM
            codes={a+b for a in BM[ca] for b in NM[cb]}
            rkey=(tuple(r[0]),tuple(r[1]))
            assert rkey not in Bmap
            Bmap[rkey]=codes;allc|=codes
        return Bmap,allc,(len(BM),len(NM))
    pairs=defaultdict(list)
    for r in rows:
        pairs[(key(triple(r[3])),key(triple(r[4])))].append((tuple(r[0]),tuple(r[1])))
    def evaluate(gs,coeff):
        A=zero
        for g,c in zip(gs,coeff):A=tadd(A,tmul(g,c))
        return key(A)
    GB=[tmul(g,odd) for g in G["b"]];GN=[tmul(g,odd) for g in G["n"]]
    bm={c:evaluate(GB,c) for c in {c[:3] for c in active}}
    nm={c:evaluate(GN,c) for c in {c[3:] for c in active}}
    Bmap=defaultdict(set);allc=set()
    for c in active:
        pair=(bm[c[:3]],nm[c[3:]])
        if pair in pairs:
            allc.add(c)
            for r in pairs[pair]:Bmap[r].add(c)
    return Bmap,allc,(len(set(bm.values())),len(set(nm.values())))
surv=None;maps={}
modulus=32
for p in primes:
    ln=(base/f"D516-coeff-{p}.txt").read_text().splitlines()[0]
    M=literal_eval(re.match(r"p=(\d+) w=(\d+) z=(\[.*?\]) M=(\[.*?\])",ln).group(4))
    need=max(2**val2(m) for m in M)
    if need>modulus:
        old=modulus;modulus=need
        surv={tuple(c[i]+old*j[[0,3,4].index(i)] if i in [0,3,4] else c[i] for i in range(7)) for c in surv for j in product(range(modulus//old),repeat=3)}
        print("Lift modulus",old,"to",modulus,"classes",len(surv))
    B,C,sz=process(p,modulus,surv);maps[p]=B
    surv=C
    print("p",p,"image sizes",sz,"local pairs",len(B),"combined",len(surv))
    assert surv
print("Final compatible coefficient classes",len(surv),"mod",modulus)
for p in primes:
    B,C,_=process(p,modulus,surv)
    R=list(B)
    print("p",p,"remaining residue pairs",len(R),"diagonal",sum(a==b for a,b in R))
    if len(R)<=30:print(R)
print("surv sample first20",sorted(surv)[:20])
print("Final coeffs",sorted(surv) if len(surv)<=64 else "omitted")
(base/'D516-coeff-survivors.json').write_text(json.dumps({'modulus':modulus,'classes':sorted(surv)}))
