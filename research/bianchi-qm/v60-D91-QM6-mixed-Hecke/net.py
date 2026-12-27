import sympy as s,math,json
from functools import reduce
x,z,w=s.symbols('x z w')
def red(f,D):
 f=s.rem(s.expand(f),z*z+6,z)
 return s.rem(f,w*w+D,w).expand()
def net(D,a,b,c,h):
 a,b,c=[s.sympify(t) for t in (a,b,c)]
 hb=h.subs(z,-z);assert red(h*hb,D)==2
 assert red(a*a+3*b*b+c*c,D)==0
 ell=[-4*a-4*b*z,24*c,84*a-36*b*z,-16*c,84*a+36*b*z,24*c,-4*a+4*b*z]
 f=0;m=[3,3,2,2,1,1,0]
 for k in range(7):
  q=red(h**(k-3),D) if k>=3 else red(hb**(3-k),D)
  q=red(2**(m[k]+min(0,k-3))*q*ell[k],D)
  f+=red(q*(x-z)**k*(x+z)**(6-k),D)
 f=red(f,D);assert z not in f.free_symbols
 cs=[f.coeff(x,i) for i in range(7)]
 v=[[c.coeff(w,j) for j in range(2)] for c in cs]
 den=s.ilcm(*[t.q for c in v for t in c]);v=[[int(den*t) for t in c] for c in v]
 g=reduce(math.gcd,(abs(a) for c in v for a in c));v=[[a//g for a in c] for c in v]
 return v
f=net(91,8,3,w,(-24-2*w+(-8+w)*z)/5)
assert f==[[-519048,-33534],[1008936,-105462],[714420,126360],[-717120,20790],[3780,-23760],[36216,1278],[-1692,239]]
assert s.rem(s.discriminant(sum((a+b*w)*x**i for i,(a,b) in enumerate(f)),x),w*w+91,w)==2**6*3**30*5**30
print("exact D6 conic, norm, linear sextic descent and discriminant verified")
