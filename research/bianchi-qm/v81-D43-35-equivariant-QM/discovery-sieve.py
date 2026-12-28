#!/usr/bin/env python3
"""Bounded discovery of rational-j QM6/QM10 candidates for 35 D43 labels."""
import json,math,itertools,sys
from fractions import Fraction
from pathlib import Path
B=Path(__file__).resolve().parent;rows=json.loads((B/'source-local.json').read_text())
def loadnet(d):
 env={};exec((B/f'net-mod{d}.py').read_text(),env);return env
nets={6:loadnet(6),10:loadnet(10)}
def primes(n):
 a=[]
 for x in range(2,n+1):
  if all(x%p for p in a if p*p<=x):a.append(x)
 return a
P=[]
for p in primes(1500):
 rt=[x for x in range(p) if (x*x-x+11)%p==0]
 if len(rt)==2:P.extend((p,(-a)%p,p,True) for a in rt)
 elif len(rt)==1:P.append((p,0,p,False))
 else:P.append((p*p,0,p,False))
P=sorted(P)[:100]
for r in rows:
 N=int(r['level'].split('.')[0]);r['sq']={(p,b):a*a for (q,b,p,sp),a in zip(P,r['aps']) if sp and N%p}
groups=[]
for r in rows:
 for G in groups:
  if abs(r['bc'])==G[0] and all(G[2].get(k,v)==v for k,v in r['sq'].items()):
   G[1].append(r['label']);G[2].update(r['sq']);break
 else:groups.append([abs(r['bc']),[r['label']],dict(r['sq'])])
print('FINGERPRINT GROUPS',len(groups),[(d,len(L),L[0]) for d,L,T in groups],flush=True)
def conic(D,loc,u,v):
 q=3 if D==6 else 2
 A=4 if D==6 else 5
 if loc=='c': # a,b rational; c=wC
  Q=u*u+q*v*v;V=A*u+q*3*v;return (Q*A-2*V*u,Q*3-2*V*v,Q)
 else: # a=wA; b,c rational
  Q=q*u*u+v*v;V=q*3*u+A*v;return(Q,Q*3-2*V*u,Q*A-2*V*v)
def hh(D,w,p):
 a0,a1,b0,b1,q={6:(-18,-4,-12,1,11),10:(-30,-15,-45,1,235)}[D]
 return ((a0+a1*w)*pow(q,-1,p)%p,(b0+b1*w)*pow(q,-1,p)%p)
def polytrace(D,loc,u,v,p,b):
 w=(-2*b-1)%p;h=hh(D,w,p);a,b0,c=conic(D,loc,u,v)
 if loc=='c':c=c*w
 else:a=a*w
 env=nets[D];return env['trace'](env['net'](a%p,b0%p,c%p,p,h),p)
cache={}
def tab(D,loc,p,b):
 key=(D,loc,p,b)
 if key not in cache:
  out=[]
  for k in range(p+1):
   u,v=(k,1) if k<p else (1,0)
   z=polytrace(D,loc,u,v,p,b);out.append(None if z is None else z*z)
  cache[key]=out
 return cache[key]
def jval(D,loc,u,v):
 a,b,c=conic(D,loc,u,v);aa=a*a*(-43 if loc=='a' else 1)
 if aa==0:return None
 if D==6:return Fraction(16*b*b,9*aa)
 return Fraction(aa-25*b*b,4*aa)
limit=int(sys.argv[1]) if len(sys.argv)>1 else 700
results=[]
for idx,(D,L,T) in enumerate(groups):
 print('GROUP',idx,D,len(L),L,flush=True)
 for loc in ['a','c']:
  tabs=[]
  den=11 if D==6 else 235
  for (p,b),t in T.items():
   if p<5 or den%p==0 or p==5 and D==10 or p>220:continue
   A=tab(D,loc,p,b);ok=[z is None or z==4*t for z in A]
   tabs.append((p,ok,b,t,sum(z==4*t for z in A),sum(z is None for z in A)))
  tabs.sort(key=lambda x:sum(x[1])/(x[0]+1))
  print(' LOC',loc,'filters',[(x[0],x[4],x[5],x[3]) for x in tabs[:10]],flush=True)
  jj={}
  if any(not any(x[1]) for x in tabs):print('impossible loc',flush=True);continue
  # Test primitive rational parameter pairs; all filters include singular cases
  # conservatively. Full other good split traces checked on survivors below.
  for v in range(limit+1):
   inv=[(pow(v,-1,p) if v%p else None) for p,_,_,_,_,_ in tabs]
   for u in range(-limit,limit+1):
    if math.gcd(u,v)!=1 or v==0 and u<0:continue
    if any(not k[(u*i)%p if i is not None else p] for (p,k,*_),i in zip(tabs,inv)):continue
    j=jval(D,loc,u,v)
    if j is None:continue
    m=0
    for (p,b),t in T.items():
     if p<5 or den%p==0 or p==5 and D==10:continue
     z=polytrace(D,loc,u,v,p,b)
     if z is not None and z*z!=4*t:break
     if z is not None:m+=1
    else:
     if m>=len(T)//2:
      if j not in jj or sum(map(abs,(u,v)))<sum(map(abs,jj[j][:2])):jj[j]=(u,v,m)
  print(' HITS',[(str(j),v,conic(D,loc,v[0],v[1])) for j,v in jj.items()],flush=True)
  for j,v in jj.items():results.append({'group':idx,'D':D,'loc':loc,'labels':L,'j':str(j),'param':v,'conic':conic(D,loc,*v[:2])})
(B/'discovery-local.json').write_text(json.dumps(results,indent=2)+'\n')
