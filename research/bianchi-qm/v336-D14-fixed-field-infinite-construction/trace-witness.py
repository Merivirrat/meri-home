import re,ast,math
from pathlib import Path
for row in (Path(__file__).parent/'models.txt').read_text().splitlines():
 x=row.split(',')[0][1:]
 C=ast.literal_eval(row[row.index('[['):-1])
 for p in range(11,500):
  if any(p%d==0 for d in range(2,math.isqrt(p)+1)):continue
  roots=[s for s in range(p) if (s*s+29)%p==0]
  if len(roots)!=2:continue
  import sympy as S
  z=S.symbols('z');out=[]
  for s in roots:
   co=[(a+b*s)%p for a,b in C]
   poly=S.Poly(sum(a*z**i for i,a in enumerate(co)),z,modulus=p)
   if poly.degree()!=6 or S.gcd(poly,poly.diff()).degree()!=0:break
   L=lambda t: 0 if t%p==0 else 1 if pow(t%p,(p-1)//2,p)==1 else -1
   tr=-(sum(L(int(poly.eval(a))) for a in range(p))+L(co[-1]))
   assert tr%2==0
   out.append(tr//2)
  if len(out)==2 and out[0]**2!=out[1]**2:
   print(x,p,roots,out,'squared distinct');break
 else:raise Exception('no witness')
print('PASS')
