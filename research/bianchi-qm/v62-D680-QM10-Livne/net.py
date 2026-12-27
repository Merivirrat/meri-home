import sympy as s,math
from functools import reduce
x,z,w=s.symbols('x z w')
D=170
def red(f):
 return s.rem(s.rem(s.expand(f),z*z+10,z),w*w+D,w).expand()
a,b,c=12,w,14;h=(-7*w-29*z)/20;hb=h.subs(z,-z)
assert red(h*hb)==s.Rational(1,5)
assert red(a*a+2*b*b+c*c)==0
ell=[10*(a*a+b*b)+2*a*b*z,16*a*c-12*b*c*z,-30*a*a+450*b*b+30*a*b*z,-40*b*c*z,30*a*a-450*b*b+30*a*b*z,-16*a*c-12*b*c*z,-10*(a*a+b*b)+2*a*b*z]
f=0;m=[0,1,1,2,2,3,3]
for k in range(7):
 q=red(h**(k-3)) if k>=3 else red(hb**(3-k))
 q=red(5**(m[k]+max(0,3-k))*q*ell[k]*z)
 f+=red(q*(x-z)**k*(x+z)**(6-k))
f=red(f);assert z not in f.free_symbols
cs=[f.coeff(x,i) for i in range(7)]
v=[[c.coeff(w,j) for j in range(2)] for c in cs]
den=s.ilcm(*[t.q for c in v for t in c]);v=[[int(den*t) for t in c] for c in v]
g=reduce(math.gcd,(abs(a) for c in v for a in c));v=[[a//g for a in c] for c in v]
assert v==[[-5374175000,-212324000],[3547824000,-688827000],[6528958500,108402000],[0,205004200],[-652895850,10840200],[-35478240,-6888270],[5374175,-212324]]
q=s.rem(s.discriminant(sum((a+b*w)*x**i for i,(a,b) in enumerate(v)),x),w*w+D,w);assert q==2**112*3**12*5**20*13**12
print("exact D10 conic, norm, quadratic net and discriminant verified")
