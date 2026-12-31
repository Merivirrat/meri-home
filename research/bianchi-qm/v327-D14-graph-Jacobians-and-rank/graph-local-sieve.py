"""Elementary certified rational CRT classes. No smoothness assertion is needed.
Data: integral monic planar graph polynomials. A modular root is necessary, not sufficient."""
from fractions import Fraction
from pathlib import Path
import json
P=json.loads((Path(__file__).resolve().parent/"graph-equations.json").read_text())
def ev(cs,x,p):
 a=0
 for c in cs:a=(a*x+c)%p
 return a
probs=[Fraction(1) for t in range(3)]
for p in [3,11,13,17,19,23,29,31,37,41,43,47]:
 ss=[]
 for eps in range(2):
  masks=set()
  for x in range(p+1):
   d=0 if x==p else (x*x+4)%p
   if d==0 and x!=p:        # h=infinity: conservatively allow
    masks.add(x);continue
   h=0 if x==p else pow(d,-1,p)
   co=[ev([a%p for a in r][::-1],h,p) for r in P[eps]]
   if any(ev(co,s,p)==0 for s in range(p)):masks.add(x)
  ss.append(masks)
 if p==3:
  assert ss[0]=={0} and ss[1]=={0,3}
 for i,s in enumerate([*ss,ss[0]&ss[1]]):probs[i]*=Fraction(len(s),p+1)
 print(p,len(ss[0]),len(ss[1]),len(ss[0]&ss[1]),"cumulative permitted union",float(probs[0]+probs[1]-probs[2]))
res=probs[0]+probs[1]-probs[2]
print("complement exact",1-res,"fraction",float(1-res))
print("eligible and certified joint A5^2, all rational parameters:",(1-res)*Fraction(3,4))
print("PASS")
