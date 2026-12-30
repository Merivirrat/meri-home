from pathlib import Path
import json,sympy as s
from fractions import Fraction
u=s.symbols('u')
for f in sorted(Path('.').glob('*-samples.json')):
 vals=json.loads(f.read_text())
 assert len(vals)==19 and len({v[0] for v in vals})==19
 for v in vals:
  assert Fraction(v[1],v[2])==Fraction(v[3])
 X=s.interpolate([(s.Rational(v[0]),s.Rational(v[3])) for v in vals],u)
 P=s.Poly(X,u);const,fac=s.factor_list(P)
 print(f.name,'degree',P.degree())
 print('constant factor',const)
 G=s.Poly(1,u)
 for F,e in fac:
  print('factor',e,F.as_expr())
  if e%2:G*=F
 H=G*const
 den,H=H.clear_denoms(convert=True)
 # multiply by denominator (inverse equivalent squareclass) and remove square integer content
 H=H*den
 c,H=H.primitive()
 core=s.prod(p for p,e in s.factorint(abs(int(c))).items() if e%2)*(1 if c>0 else -1)
 H=H*core
 print('squareclass polynomial',H.as_expr())
 Path(f.name.replace('-samples.json','-squareclass.txt')).write_text(str(H.as_expr())+'\n')
 print('PASS')
