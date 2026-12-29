"""Exact F0 S-squareclass evaluation for the residual discriminant sign."""
from pathlib import Path
import json
here=Path(__file__).resolve().parent
data=json.loads((here/'sunit_certificate.json').read_text())
units=[tuple(v)for v,_,_ in data['Sunit_witnesses']]+[(-3,0,0)]
places=[]
for line in (here/'twist43_primes.log').read_text().splitlines():
 if not line.endswith('PASS'):continue
 p,b,t1,pred,S1,axis,_=line.split();p,b,t1,pred,S1=map(int,(p,b,t1,pred,S1))
 assert S1-2*p==pred
 if t1%3:places.append((p,b,t1,pred))
def vector(v):
 m=0
 for i,(p,b,_,_) in enumerate(places):
  assert pow(-19%p,(p-1)//2,p)==1
  d=(b*b+8*b+12)*pow(14,-1,p)%p
  z=(v[0]+v[1]*b+v[2]*d)%p
  assert z
  c=pow(z,(p-1)//2,p)
  assert c in (1,p-1)
  if c==p-1:m|=1<<i
 return m
basis={}
def insert(v):
 while v:
  h=v.bit_length()-1
  if h in basis:v^=basis[h]
  else:basis[h]=v;return True
 return False
assert vector((-19,0,0))==0
for v in units:
 w=vector(v);assert insert(w)
 print(v,hex(w))
assert len(places)==81 and len(basis)==11
print('places',len(places),'rank',len(basis),'kernel precisely span(-19)')
