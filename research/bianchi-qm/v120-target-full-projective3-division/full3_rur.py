import json,pathlib,sys,time
from fractions import Fraction as F
import p3_lift_lib as L
here=pathlib.Path(__file__).resolve().parent;D=json.loads((here/'full3_lifts.json').read_text());R=json.loads((here/'full3_factors.json').read_text())
k=D['k'];p=2791;L.p=p;M=D['results'][0][1]
# choose fixed normalization H linear, nonzero in all modp reductions
Hk=next(k for k in range(p) if all((x[5]+k*x[4])%p for _,_,_,pts in D['results'] for x in pts));print('H=h3+',Hk,'h2',flush=True)
def qmod(a,b,w):
 a=F(a);b=F(b)
 return (a.numerator*pow(a.denominator,-1,M)+b.numerator*pow(b.denominator,-1,M)*w)%M
def evalp(f,x,m):
 y=0
 for a in reversed(f):y=(y*x+a)%m
 return y
def interpolate(xs,ys,m):
 P=[1]
 for x in xs:P=L.mul(P,[-x,1],m)
 out=[0]*len(xs)
 for x,y in zip(xs,ys):
  q=[0]*len(xs);q[-1]=P[-1]
  for i in range(len(xs)-2,-1,-1):q[i]=(P[i+1]+x*q[i+1])%m
  assert (P[0]+x*q[0])%m==0
  den=evalp(q,x,m);assert den%p;fac=y%m
  out=[(v+fac*a)%m for v,a in zip(out,q)]
 return out
outputs=[]
for fd in R:
 deg=fd['degree'];side=[]
 for w,m,_,pts in D['results']:
  f=[qmod(a,b,w)for a,b in fd['coefficients_ascending']]
  # coefficient reconstruction from modulo M may be exact if samples separate; require all expected roots even to full M.
  qq=[]
  for pt in pts:
   r=(pt[0]+k*pt[1])%m
   if evalp(f,r,p)==0:
    assert evalp(f,r,m)==0
    qq.append((r,pt))
  assert len(qq)==deg
  xs=[r for r,_ in qq];vals=[[],[],[],[],[],[],[],[]]
  tw=1 if len(side)==0 else 3
  for rr,pt in qq:
   H=(pt[5]+Hk*pt[4])%m;Hi=pow(H,-1,m)
   v=[pt[0],pt[1],pt[6]*pow(tw,-1,m)%m]+[h*Hi%m for h in pt[2:6]]+[H*H*pow(tw,-1,m)%m]
   for row,item in zip(vals,v):row.append(item)
  side.append((w,[interpolate(xs,v,m) for v in vals]))
 w,P=side[0];v,Q=side[1];wi=pow(w-v,-1,M)
 out=[]
 for label,P0,Q0 in zip(['u0','u1','c','h0/H','h1/H','h2/H','h3/H','Hsq'],P,Q):
  co=[]
  for idx,(x,y)in enumerate(zip(P0,Q0)):
   b=(x-y)*wi%M;a=(x-b*w)%M
   try:co.append([str(L.reconstruct(a,M)),str(L.reconstruct(b,M))])
   except ValueError as e:
    print('failure degree',deg,'label',label,'coefficient',idx,flush=True);raise
  print('deg',deg,label,'maxlen',max(len(t)for item in co for t in item),flush=True)
  out.append(co)
 outputs.append({'degree':deg,'R':fd['coefficients_ascending'],'numerator_polynomials':out})
(here/'full3_rur.json').write_text(json.dumps({'Hk':Hk,'k':k,'sources':outputs},indent=2)+'\n')
print('all rational univariate representation numerators recovered',flush=True)
