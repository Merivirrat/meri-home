#!/usr/bin/env python3
from itertools import combinations

def rank(rows):
    piv={}
    for v in rows:
        while v:
            p=v.bit_length()-1
            if p in piv:v^=piv[p]
            else:piv[p]=v;break
    return len(piv)
def masks(d):return [m for m in range(1,32) if m.bit_count()<=d]
def row(v,d):return sum((1<<i) for i,m in enumerate(masks(d)) if v&m==m)
def act(v):
    t,x,y,u,w=[(v>>i)&1 for i in range(5)]
    return t+2*y+4*(x^y)+8*w+16*(u^w)
def f(v):
    t,x,y,u,w=[(v>>i)&1 for i in range(5)]
    return t*(x^y^(x*y)^u^w^(u*w))
assert all(act(act(act(v)))==v and f(act(v))==f(v) for v in range(32))
T=[v for v in range(32) if not f(v)]
a=rank(row(v,2) for v in T);b=rank(row(v,3) for v in T);c=rank(row(v,3)^row(act(v),3)^row(act(act(v)),3) for v in T)
# The cubic top is t∧(x∧y+u∧w), evaluated in the exterior square basis.
P=[m for m in range(1,32) if m.bit_count()==2];supp={1+2+4,1+8+16}
r=rank(sum(1<<j for j,m in enumerate(P) if not m>>i&1 and m+(1<<i) in supp) for i in range(5))
assert (len(T),a,b,c,r)==(26,15,24,8,5)
print('points incl zero',len(T),'quadratic',a,'/15 ordinary cubic',b,'/25 invariant cubic',c,'/9 contraction rank',r)
