"""Independent finite-field verification of every product residue disc and 2-sieve."""
import ast, re, sys
from pathlib import Path
from math import gcd,lcm
from itertools import product, combinations
p=int(sys.argv[1]); data=Path(sys.argv[2]).read_text().splitlines()
m=re.match(r"p=(\d+) w=(\d+) z=(\[.*?\]) M=(\[.*?\]) octic=(\[.*?\])",data[0])
assert int(m.group(1))==p
zs,Ms,co=map(ast.literal_eval,m.groups()[2:])
assert (p,co[-1]) and co[-1]%p
pairs={(1,t,y) for t in range(p) for y in range(p) if (y*y-sum(c*pow(t,i,p) for i,c in enumerate(co)))%p==0}
pairs|={(2,0,y) for y in range(p) if (y*y-co[-1])%p==0}
def rank(M):
    M=[list(v) for v in M];r=0
    for k in range(len(M[0])):
        piv=next((i for i in range(r,len(M)) if M[i][k]%p),None)
        if piv is None:continue
        M[r],M[piv]=M[piv],M[r]
        a=pow(M[r][k],-1,p);M[r]=[a*x%p for x in M[r]]
        for i in range(r+1,len(M)):
            b=M[i][k]%p;M[i]=[(x-b*y)%p for x,y in zip(M[i],M[r])]
        r+=1
        if r==len(M):break
    return r
m=re.match(r"global normalized log columns (\[\[.*?\]\]) H=\[(.*?)\]$",data[1])
B=ast.literal_eval(m.group(1));H=[list(map(int,r.split(','))) for r in m.group(2).split(';')]
assert rank(B)==3 and rank(H)==3 and all(sum(x*y for x,y in zip(h,b))%p==0 for h in H for b in B)
DA={};DB={};reds={};gens={};rows={}
pat=re.compile(r"disc (-?1) (\[.*?\]) lifts=(\[.*?\]) scaled logs=(\[\[.*?\]\]) intercept=(\[.*?\]) deriv=(\[.*?\])$")
def pkey(P):return None if P==[0] else tuple(P)
def trip(Q):return tuple(pkey(q) for q in Q)
def key(Q):return tuple((0,) if q is None else tuple(q) for q in Q)
for ln in data[2:]:
    m=pat.fullmatch(ln)
    if m:
        sg=int(m.group(1));k,ks,ls,a,d=map(ast.literal_eval,m.groups()[1:])
        dd=[(ls[1][i]-ls[0][i])*pow(ks[1]-ks[0],-1,p)%p for i in range(3)]
        aa=[(ls[0][i]-ks[0]*dd[i])%p for i in range(3)]
        assert a==aa and d==dd
        D=DA if sg==1 else DB;kk=tuple(k);assert kk not in D;D[kk]=(a,d)
    elif ln.startswith("GENBASE "):gens[0]=[trip(g) for g in ast.literal_eval(ln[8:])]
    elif ln.startswith("GENNONBASE "):gens[1]=[trip(g) for g in ast.literal_eval(ln[11:])]
    elif ln.startswith("REDROW "):
        k,A,B=ast.literal_eval(ln[7:]);reds[tuple(k)]=(trip(A),trip(B))
    elif ln.startswith("SIEVEROW "):
        a,b,offset,su,di=ast.literal_eval(ln[9:]);rows[(tuple(a),tuple(b))]=(tuple(offset),key(trip(su)),key(trip(di)))
assert DA.keys()==DB.keys()==reds.keys()==pairs
# exact elliptic group arithmetic; reduction models y²=x(x-z)(x+3z)
def add(P,Q,z):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u:
        if (y+v)%p==0:return None
        assert y==v
        m=(3*x*x+4*z*x-3*z*z)*pow(2*y,-1,p)%p
    else:m=(v-y)*pow(u-x,-1,p)%p
    a=(m*m-2*z-x-u)%p;b=(m*(x-a)-y)%p
    assert (b*b-a*(a-z)*(a+3*z))%p==0
    return a,b
def ta(A,B):return tuple(add(a,b,z)for a,b,z in zip(A,B,zs))
def neg(A):return tuple(None if a is None else (a[0],-a[1]%p)for a in A)
zero=(None,None,None)
def tm(A,n):
    R=zero
    while n:
        if n&1:R=ta(R,A)
        n//=2;A=ta(A,A)
    return R
def odd(n):
    while n%2==0:n//=2
    return n
of=lcm(*(odd(n)for n in Ms))
def subgroup(gs):
    H={zero}
    for g in gs:
        g=tm(g,of);L=[zero];a=g
        while a!=zero:
            L.append(a);a=ta(a,g)
            assert len(L)<=lcm(*Ms)
        H={ta(a,b) for a in H for b in L}
    return {key(a)for a in H}
GB,GN=subgroup(gens[0]),subgroup(gens[1])
# Projecting once before combining is equivalent to projecting the sum/difference.
RP={k:(tm(a,of),tm(b,of))for k,(a,b)in reds.items()}
def hvec(v,block):return tuple(sum(H[i][3*block+j]*v[j]for j in range(3))%p for i in range(3))
A={k:(hvec(a,0),hvec(d,0))for k,(a,d)in DA.items()}
B={k:(hvec(a,1),hvec(d,1))for k,(a,d)in DB.items()}
n_aff=0;actual={};deficient=0
for ka,(a,d)in A.items():
    for kb,(b,e)in B.items():
        r=tuple((-a[i]-b[i])%p for i in range(3))
        pivot=None
        for i,j in [(0,1),(0,2),(1,2)]:
            delta=(d[i]*e[j]-d[j]*e[i])%p
            if delta:
                iv=pow(delta,-1,p)
                k=(r[i]*e[j]-r[j]*e[i])*iv%p
                l=(d[i]*r[j]-d[j]*r[i])*iv%p
                pivot=(k,l);break
        if pivot is None:
            ok=rank([d,e,r])==rank([d,e])
            if not ok:continue
        else:
            k,l=pivot
            if any((d[i]*k+e[i]*l-r[i])%p for i in range(3)):continue
        n_aff+=1
        P=RP[ka][0];Q=RP[kb][1]
        su=key(ta(P,Q));di=key(ta(P,neg(Q)))
        if su in GB and di in GN:
            if pivot is None:deficient+=1;pivot=tuple("rank deficient")
            actual[(ka,kb)]=(pivot,su,di)
assert actual==rows, (len(actual),len(rows),actual.keys()^rows.keys())
print("p",p,"points",len(pairs),"product discs",len(pairs)**2,"affine survivors",n_aff,"2-primary subgroup sizes",len(GB),len(GN),"exact SIEVEROW count",len(rows),"rank-deficient",deficient)
