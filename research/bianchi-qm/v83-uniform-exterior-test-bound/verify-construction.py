#!/usr/bin/env python3
"""Small exact independent checks of the explicit exterior-rank orbit-set construction."""
from math import comb
class Span:
    def __init__(self):self.p={}
    def add(self,v):
        while v:
            j=v.bit_length()-1
            if j in self.p:v^=self.p[j]
            else:self.p[j]=v;return True
        return False
    def __len__(self):return len(self.p)
def ev(v,ms):return sum(1<<i for i,m in enumerate(ms) if v&m==m)
def check(a,b):
    n=a+2*b
    def act(v):
        w=v&((1<<a)-1)
        for j in range(b):
            p=a+2*j;x=v>>p&1;y=v>>(p+1)&1;w|=y<<p|(x^y)<<(p+1)
        return w
    def admissible(v):
        if v&((1<<a)-1)==0:return True
        pairs=[v>>(a+2*j)&3 for j in range(b)]
        return len(set(t for t in pairs if t))<=1
    S=[v for v in range(1<<n) if admissible(v)];assert all(admissible(act(v)) for v in S)
    ms2=[i for i in range(1,1<<n) if i.bit_count()<=2];ms3=[i for i in range(1,1<<n) if i.bit_count()<=3]
    q=Span();c=Span();o=Span();T=[]
    for v in S:
        q.add(ev(v,ms2));c.add(ev(v,ms3))
        if o.add(ev(v,ms3)^ev(act(v),ms3)^ev(act(act(v)),ms3)):T.append(v)
    w=a*comb(b,2);d=a+comb(a,2)+comb(a,3)+(a+1)*b*b+2*comb(b,3)
    assert len(q)==len(ms2) and len(c)==len(ms3)-w and len(T)==d-w
    qt=Span()
    for v in T:
        for z in [v,act(v),act(act(v))]:qt.add(ev(z,ms2))
    assert len(qt)==len(ms2)
    print(a,b,'n',n,'admissible points',len(S),'ordinary cubic nullity',len(ms3)-len(c),'invariant rank',len(o),'/',d,'selected orbits',len(T),'quadratic rank',len(qt),'/',len(ms2))
for a,b in [(1,2),(3,2),(4,2),(2,3),(1,4),(2,4)]:check(a,b)
