import sympy as s
x,y,z=s.symbols('x y z');vs=(x,y,z)
for p in (5,13,17,29,37):
 for i in range(p):
  if (i*i+1)%p: continue
  a=-2-i;b=-1-i
  F=a*x**4+7*b*x**3*z+3*x*x*y*y-3*a*a*x*x*z*z-6*b*x*y*z*z-5*a*b*x*z**3+2*y**3*z+3*a*y*y*z*z+2*a*a*y*z**3-4*b*b*z**4
  G=[s.diff(F,v) for v in vs]
  assert all(list(s.groebner([f.subs(v,1) for f in [F]+G],*[w for w in vs if w!=v],modulus=p))==[1] for v in vs)
  print('smooth',p,i)
