from itertools import product
from math import gcd
def trace(p,A,B):
    if (4*A**3+27*B**2)%p==0:return None
    return -sum(0 if (v:=(x**3+A*x+B)%p)==0 else (1 if pow(v,(p-1)//2,p)==1 else -1) for x in range(p))
# Search small Gaussian A,B, independently choose least |coeff| with desired traces.
ps=[(5,2),(13,5)]
vals=sorted(product(range(-12,13),repeat=2),key=lambda z:(z[0]*z[0]+z[1]*z[1],abs(z[0])+abs(z[1]),z))
for a,c in vals:
 if not(a or c):continue
 for b,d in vals:
  if all(trace(p,(a+c*r)%p,(b+d*r)%p)==0 and trace(p,(a-c*r)%p,(b-d*r)%p)==1 for p,r in ps):
   print('A =',a,c,'B =',b,d)
   for p,r in ps:
    print(p,r,[(s,(a+c*s)%p,(b+d*s)%p,trace(p,(a+c*s)%p,(b+d*s)%p)) for s in (r,-r%p)])
   quit()
raise Exception('no model')
