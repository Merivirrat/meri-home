from pathlib import Path
import itertools,ast
from itertools import product,combinations
rows=[ast.literal_eval(l) for l in Path("z4-local.log").read_text().splitlines() if l.startswith('["Z4"')]
data={tuple(r[1:3]):r[3:] for r in rows}
places=[(11,0),(11,1),(23,20),(31,5)]
A,T=zip(*(data[k] for k in places))
def ev(c,M):return tuple(sum(c[i]*M[i][j] for i in range(4))%4 for j in range(len(M[0])))
inv={ev(c,A[0])+ev(c,A[1]):c for c in product(range(4),repeat=4)};assert len(inv)==256
def code(v):return sum((x%2)<<j for j,x in enumerate(v))+(sum((x//2)<<j for j,x in enumerate(v))<<6)
P=set()
for x,y,v,w in product(*T):
    c=inv[tuple(x+y)];g=ev(c,A[2])+ev(c,A[3]);P.add(code([(u-t)%4 for u,t in zip(v+w,g)]))
assert 0 not in P
print("discrepancy images",len(P),"of",4096)
def subg(gs):
    vals=[0]
    for g in gs:vals+= [g^a for a in vals]
    return vals
def decode(z):return [(z>>j&1)+2*((z>>(6+j))&1) for j in range(6)]
def run(r):
    seen=0;tested=0;ct=0;ex=None
    for J in combinations(range(6),r):
        non=[j for j in range(6) if j not in J];ofs=[(i,j) for i in range(r) for j in non if j>J[i]]
        W=subg([1<<j for j in non])
        for x in range(1<<len(ofs)):
            V=[1<<j for j in J]
            for n,(i,j) in enumerate(ofs):
                if x>>n&1:V[i]|=1<<j
            vs=subg(V);seen+=1
            if any((v<<6) in P for v in vs):continue
            def rem(c):
                for i,j in enumerate(J):
                    if c>>j&1:c^=V[i]
                return c
            carry=[rem(sum(0 for j in [])) for _ in vs]
            for i in range(1,len(vs)):
                k=i.bit_length()-1;j=i^(1<<k)
                carry[i]=rem(carry[j]^(vs[j]&V[k]))
            good=[{u for u in W if all((v|((u^n)<<6)) not in P for n in vs)} for v in vs]
            if any(not z for z in good):continue
            for lift in product(*(good[1<<i] for i in range(r))):
                tested+=1;ls=subg(list(lift))
                if all((ls[j]^carry[j]) in good[j] for j in range(len(vs))):
                    ct+=1
                    if ex is None:ex=[decode(v|(l<<6)) for v,l in zip(V,lift)]
    return (r,seen,tested,ct,ex)
for r in (5,4,3,2,1,0):
    ret=run(r);print("free subgroups",ret,flush=True)
    if ret[3]: break
if ret[4] is not None:
    U=ret[4];chars=[v for v in product(range(4),repeat=6) if all(sum(u*w for u,w in zip(z,v))%4==0 for z in U)]
    basis=[];vs={0}
    for h in chars:
        p=sum((u%2)<<j for j,u in enumerate(h))
        if p not in vs: basis.append(h);vs |= {p^j for j in vs}
    assert len(basis)==6-r and all(any(sum(a*b for a,b in zip(h,decode(z)))%4 for h in basis) for z in P)
    print("minimal number of Z/4 functionals",len(basis),"third- and fourth-place coordinates",basis)
    for h in basis:
        vals=tuple((-sum(a*b for a,b in zip(h,ev(c,A[2])+ev(c,A[3]))))%4 for c in ([1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]))
        yh=next(z for z in product(range(4),repeat=4) if tuple(sum(j*v for j,v in zip(z,ev(c,A[0])+ev(c,A[1])))%4 for c in ([1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]))==vals)
        print("full local character",yh[:2],yh[2:],h[:2],h[2:])

