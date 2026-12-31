import ast,math,sympy as S
from pathlib import Path
rows=[(r.split(',')[0][1:],ast.literal_eval(r[r.index('[['):-1])) for r in (Path(__file__).parent/'models.txt').read_text().splitlines()]
z=S.symbols('z')
def signature(C,p,roots):
 out=[]
 for s in roots:
  f=S.Poly(sum(((a+b*s)%p)*z**i for i,(a,b) in enumerate(C)),z,modulus=p)
  if f.degree()!=6 or S.gcd(f,f.diff()).degree()!=0:return
  L=lambda t:0 if t%p==0 else 1 if pow(t%p,(p-1)//2,p)==1 else -1
  v=-(sum(L(int(f.eval(a))) for a in range(p))+L(int(f.LC())))
  assert v%2==0
  out.append((v//2)**2)
 return out
for p in range(11,500):
 if any(p%d==0 for d in range(2,math.isqrt(p)+1)):continue
 roots=[s for s in range(p) if (s*s+29)%p==0]
 if len(roots)!=2:continue
 ss=[signature(C,p,roots) for _,C in rows]
 if any(v is None for v in ss):continue
 print(p,ss)
 if len({tuple(sorted(v)) for v in ss})==3:
  print("three disjoint up to conjugation modulo twist PASS");break
else:raise Exception('no separating prime')
