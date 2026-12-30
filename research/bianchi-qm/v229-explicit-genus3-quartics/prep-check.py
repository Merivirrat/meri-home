from pathlib import Path
import json,sympy as s
x,y,z=s.symbols('x y z')
files=['quartic31.json','quartic59.json']
models=[]
for f in files:
 J=json.loads(Path(f).read_text());p=s.Add(*[int(c)*x**i*y**j*z**k for ((i,j,k),c) in zip(J['points'],J['primitive_coefficients'])])
 models.append(p);print(f,p)
Path('quartic-models.txt').write_text('\n'.join(str(p) for p in models)+'\n')
# verify smoothness over Q and finite-field smoothness, exactly via 3 projective charts.
def smooth(P,p=None):
 if p is None:
  opt={'domain':s.QQ}
 else:opt={'modulus':p}
 for a,b,c in [(x,y,z),(y,z,x),(z,x,y)]:
  Q=s.Poly(P.subs(c,1),a,b,**opt).as_expr()
  G=s.groebner([Q,s.diff(Q,a),s.diff(Q,b)],a,b,**opt)
  if not G.contains(s.Integer(1)):return False
 return True
for P in models:assert smooth(P)
for D,P,J in zip((31,59),models,[json.loads(Path(f).read_text()) for f in files]):
 with open(f'good-{D}.txt','w') as f:
  for p in s.primerange(5,200):
   if smooth(P,p):f.write(str(p)+'\n')
print('PASS smooth Q models')
