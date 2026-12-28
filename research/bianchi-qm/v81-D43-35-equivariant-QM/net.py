from pathlib import Path
import sympy as s,math,json
from functools import reduce
B=Path(__file__).resolve().parent;x,z,w=s.symbols('x z w')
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

def net6():
 return net(43,-4,3,w,(-18-4*w+(-12+w)*z)/11)
def net10():
 D=43;a,b,c=-5,3,w;h=(-30-15*w+(-45+w)*z)/235;hb=h.subs(z,-z)
 def red(f):return s.rem(s.rem(s.expand(f),z*z+10,z),w*w+D,w).expand()
 assert red(h*hb)==s.Rational(1,5);assert red(a*a+2*b*b+c*c)==0
 ell=[10*(a*a+b*b)+2*a*b*z,16*a*c-12*b*c*z,-30*a*a+450*b*b+30*a*b*z,-40*b*c*z,30*a*a-450*b*b+30*a*b*z,-16*a*c-12*b*c*z,-10*(a*a+b*b)+2*a*b*z]
 f=0;m=[0,1,1,2,2,3,3]
 for k in range(7):
  q=red(h**(k-3)) if k>=3 else red(hb**(3-k))
  q=red(5**(m[k]+max(0,3-k))*q*ell[k]*z)
  f+=red(q*(x-z)**k*(x+z)**(6-k))
 f=red(f);assert z not in f.free_symbols
 v=[[f.coeff(x,i).coeff(w,j) for j in range(2)] for i in range(7)]
 den=s.ilcm(*[t.q for c in v for t in c]);v=[[int(den*t) for t in c] for c in v]
 g=reduce(math.gcd,(abs(a) for c in v for a in c));return [[a//g for a in c] for c in v]
out={}
for D,F in [(6,net6()),(10,net10())]:
 f=sum((a+b*w)*x**i for i,(a,b) in enumerate(F));disc=s.rem(s.discriminant(f,x),w*w+43,w)
 norm=s.rem(disc*disc.subs(w,-w),w*w+43,w);assert not norm.free_symbols
 print(D,F,'discNorm',s.factorint(int(norm)),flush=True);out[D]={'F':F,'discNorm':int(norm)}
expected=json.loads((B/'net-models.json').read_text());assert {str(d):v for d,v in out.items()}==expected
print("Exact two conics, descent norms, both seven-coefficient sextics and discriminant norms verified")
