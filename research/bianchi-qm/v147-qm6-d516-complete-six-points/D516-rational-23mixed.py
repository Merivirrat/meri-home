"""Independent saturation at 3, then mixed 2×3 Mordell-Weil coefficient sieve."""
from ast import literal_eval
from pathlib import Path
from itertools import product
from collections import defaultdict
import json,sys
LPRIME=int(sys.argv[1]) if len(sys.argv)>1 else 23
LEXP=1
base=Path(__file__).parent
def vp(n,p):
    k=0
    while n%p==0:n//=p;k+=1
    return k
class Place:
    def __init__(self,data,degree):
        self.degree=degree
        if degree==1:
            self.p,h,d,self.M,gens,targets=data;self.G=[0,0,1];self.d=(d,0)
            def pt(q):return None if q==[0] else tuple((t,0) for t in q)
        else:
            self.p,self.G,d,self.M,gens,targets=data; self.d=tuple(d)
            def pt(q):return None if q==[0] else tuple(tuple(t) for t in q)
        self.gens=list(map(pt,gens));self.targets=list(map(pt,targets))
    def fa(self,a,b):p=self.p;return((a[0]+b[0])%p,(a[1]+b[1])%p)
    def fn(self,a):p=self.p;return(-a[0]%p,-a[1]%p)
    def fs(self,a,b):return self.fa(a,self.fn(b))
    def fm(self,a,b):p=self.p;g0,g1,_=self.G;return((a[0]*b[0]-g0*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0]-g1*a[1]*b[1])%p)
    def fi(self,a):
        p=self.p;g1=self.G[1];ac=((a[0]-g1*a[1])%p,(-a[1])%p);n=self.fm(a,ac);assert n[1]==0 and n[0];k=pow(n[0],-1,p);return(k*ac[0]%p,k*ac[1]%p)
    def fd(self,a,b):return self.fm(a,self.fi(b))
    def sc(self,k,a):p=self.p;return(k*a[0]%p,k*a[1]%p)
    def add(self,P,Q):
        if P is None:return Q
        if Q is None:return P
        x,y=P;u,v=Q;d=self.d
        if x==u:
            if self.fa(y,v)==(0,0):return None
            assert y==v
            m=self.fd(self.fs(self.fa(self.sc(3,self.fm(x,x)),self.sc(4,self.fm(d,x))),self.sc(3,self.fm(d,d))),self.sc(2,y))
        else:m=self.fd(self.fs(v,y),self.fs(u,x))
        xx=self.fs(self.fs(self.fs(self.fm(m,m),self.sc(2,d)),x),u);yy=self.fs(self.fm(m,self.fs(x,xx)),y)
        assert self.fm(yy,yy)==self.fm(xx,self.fm(self.fs(xx,d),self.fa(xx,self.sc(3,d))))
        return xx,yy
    def mul(self,A,n):
        R=None
        while n:
            if n&1:R=self.add(R,A)
            n//=2;A=self.add(A,A)
        return R
    def sat(self,l):
        if vp(self.M,l)!=1:return None
        G=[self.mul(g,self.M//l) for g in self.gens[:2]]
        return {(a,b) for a,b in product(range(l),repeat=2) if self.add(self.mul(G[0],a),self.mul(G[1],b)) is None}
    def sieve(self,active):
        k2=min(vp(self.M,2),10);k3=min(vp(self.M,LPRIME),LEXP)
        if k3==0:return active
        A=2**k2;B=LPRIME**k3;m=A*B;q=self.M//m
        G=[self.mul(g,q) for g in self.gens];T={self.mul(t,q) for t in self.targets}
        assert all(self.mul(t,m) is None for t in G+list(T))
        def crt(a,b):return (a+A*((b-a)*pow(A,-1,B)%B))%m
        # Cache reduced combinations; coefficients have finite period m.
        tabs=[]
        for i,g in enumerate(G):
            tab=[None]
            for k in range(1,m if i<2 else 2):tab.append(self.add(tab[-1],g))
            tabs.append(tab)
        cache={}
        out=set()
        for c in active:
            a,b,t1,t2,c3,d3=c
            cc=(crt(a,c3),crt(b,d3),t1,t2)
            if cc not in cache:
                r=None
                for tab,k in zip(tabs,cc):r=self.add(r,tab[k])
                cache[cc]=r in T
            if cache[cc]:out.add(c)
        return out
places=[]
for fn,prefix,d in [('D516-rational-sieve.log','PLACE ',1),('D516-rational-sieve2.log','PLACE2 ',2)]:
    for line in (base/fn).read_text().splitlines():
        if line.startswith(prefix):places.append(Place(literal_eval(line[len(prefix):]),d))
K=set(product(range(LPRIME),repeat=2))
for P in places:
    S=P.sat(LPRIME)
    if S is not None:
        old=K;K=K&S
        if old!=K:print(str(LPRIME)+"-saturation witness",P.p,P.degree,P.M,"kernel",sorted(S),"intersection",sorted(K))
        if K=={(0,0)}:break
assert K=={(0,0)}
data=json.loads((base/'D516-rational-active.json').read_text());assert data['modulus']==1024
orig={tuple(c):{tuple(tuple(x) for x in v) for v in vv} for c,vv in data['orig']}
coeff23={(tuple(k),tuple(k)):tuple(v) for k,v in json.loads((base/'D516-coeff23.json').read_text())}
active={tuple(c)+coeff23[r] for c in data['classes'] for r in orig[(c[0]%64,c[1]%64,c[2],c[3])] if r in coeff23}
def residues(active):return {r for c in active for r in orig[(c[0]%64,c[1]%64,c[2],c[3])] if r in coeff23 and coeff23[r]==c[4:]}
print("mixed initial",len(active),"pairs",len(residues(active)))
# Primes with larger 2/3-part first.
for P in sorted(places,key=lambda Q:min(vp(Q.M,2),10)+min(vp(Q.M,LPRIME),LEXP),reverse=True):
    n=len(active);active=P.sieve(active)
    if len(active)!=n:
        rs=residues(active);print("mixed",P.p,P.degree,P.M,"classes",len(active),"pairs",len(rs),sorted(rs))
        assert active
        if len(rs)==2:break
print("FINAL mixed",len(active),"pairs",sorted(residues(active)))
