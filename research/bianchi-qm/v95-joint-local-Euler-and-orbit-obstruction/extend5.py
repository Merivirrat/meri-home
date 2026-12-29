from local5 import *
from math import gcd
from sympy.ntheory.modular import solve_congruence
for sh in [0,1]:
 checked=hits=0
 for q in range(Q):
  try:o=get(q,sh,ordonly=True)
  except ZeroDivisionError:continue
  g=gcd(o,1716)
  for r in range(4%g,o,g):
   try:out=get(q,sh,r)
   except ZeroDivisionError:continue
   checked+=1
   if abs(out[-1])==308:
    hits+=1
    z,period=solve_congruence((4,1716),(r,o))
    print('MATCH',sh,q,digits(q),'order',o,'residue',r,'mult',z,'period',period,out,flush=True)
 print('summary',sh,checked,hits,flush=True)
