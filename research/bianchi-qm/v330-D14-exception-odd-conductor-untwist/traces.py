from math import isqrt
C=[(-12750385648,752242904),(3549580776,-873176472),(-2680387220,937597360),(-826728980,-308070840),(266808430,96632410),(-183303414,1347108),(913132,-2951961)]
def leg(a,p):
 a%=p
 return 0 if not a else (1 if pow(a,(p-1)//2,p)==1 else -1)
def ev(co,x,p):
 v=0
 for a in reversed(co):v=(v*x+a)%p
 return v
def tr(p,s):
 co=[(a+b*s)%p for a,b in C]
 b=leg(161-29*s,p)
 assert b!=0
 v=-b*(sum(leg(ev(co,x,p),p) for x in range(p))+leg(co[-1],p))
 assert v%2==0
 return v//2
cands={1,-1,2,-2}
for p in range(11,250):
 if any(p%d==0 for d in range(2,isqrt(p)+1)) or p in (13,29,43):continue
 ss=[s for s in range(p) if (s*s+29)%p==0]
 if not ss:continue
 a,b=[tr(p,s) for s in ss]
 assert a*a==b*b,(p,a,b)
 if a:
  cands={c for c in cands if leg(c,p)*a==b}
 print(p,a,b,cands)

assert cands=={-2}
print("PASS")
