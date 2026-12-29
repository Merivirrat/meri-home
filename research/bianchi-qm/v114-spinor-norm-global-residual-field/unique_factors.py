"""Derive whole split-place quartics from t where Hasse-bounded factorization is unique."""
import pathlib,math,collections
here=pathlib.Path(__file__).resolve().parent
counts=collections.Counter();unique=0;new=0;ps=set()
for ln in (here/'twist43_primes.log').read_text().splitlines():
 if not ln.endswith('PASS'):continue
 p,b,t,pred,S1,axis,_=ln.split();p,b,t,pred,S1=map(int,(p,b,t,pred,S1))
 assert S1-2*p==pred # untwisted axes are fixed
 assert t!=0
 H=math.isqrt(4*p);a=abs(t)
 opts=[(d,a//d)for d in range(1,math.isqrt(a)+1)if a%d==0 and a//d<=H]
 assert opts
 counts[len(opts)]+=1
 if len(opts)==1:
  u,v=opts[0];e2=p*(u*u+v*v)-2*p*p
  # v112 already counted all 3 at p137 and b55 at p881
  prior=p==137 or (p==881 and b==55)
  new+=not prior;unique+=1;ps.add(p)
  print(p,b,t,'|half traces|',u,v,'e2',e2,'prior direct' if prior else 'NEW FULL')
print('candidates histogram',dict(sorted(counts.items())))
print('unique full places',unique,'rational primes',len(ps),'new full places',new)
assert unique==60 and new==56 and len(ps)==20
