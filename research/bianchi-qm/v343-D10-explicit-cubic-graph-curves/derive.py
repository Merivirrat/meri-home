import sympy as s
B,y,T,x,z,t,a,b,h=s.symbols('B y T x z t a b h')
R=x**3-30*x**2-4*(225+48*y)*x+120*(225+48*y)-256*y**2
U=s.expand(R.subs(x,x+10))
assert s.expand(U-(x**3-(192*y+1200)*x-256*y*y+3840*y+16000))==0
p=-192*y-1200;q=-256*y*y+3840*y+16000
assert s.factor((q/2)**2+(p/3)**3)==16384*y*y*(y-50)*(y+4)
T0=(4-B*B)/2;y0=108/T0-4
d=s.factor((-q/2).subs(y,y0)+6912*y0*B/T0)
assert s.cancel(d-1728*(B+10)**3/((B-2)**2*(B+2)))==0
print('Cardano Kummer element',d)
F=-2*(51*t*t-2*t+26)
u=(-2*t-1+z)/53
num,den=s.fraction(s.together((1-u)/(3*u+1)))
num1=s.rem(num*den.subs(z,-z),z*z-F,z);den1=s.rem(den*den.subs(z,-z),z*z-F,z)
r=-(3*t*t+2*t-24+2*z)/(9*t*t-6*t+28)
n,d=s.fraction(s.together(num1/den1-r));assert s.rem(n,z*z-F,z)==0
N=(t*t+2*t+28)/(9*t*t-6*t+28)
n,d=s.fraction(s.together(r*r.subs(z,-z)-N));assert s.rem(n,z*z-F,z)==0
print('Kummer ratio on pencil',r,'norm',N)
# cube norm: t quadratic
c=s.symbols('c')
P=(9*c**3-1)*t*t+(-6*c**3-2)*t+28*(c**3-1)
D=s.factor(s.discriminant(P,t))
assert s.expand(D-4*(-243*c**6+286*c**3-27))==0
print('norm genus two RHS',D/4,'squarefree',s.discriminant(D,c)!=0)
# ratio cube: (w-1)/(w+1)=a sqrt(F); tanh identity
T0=3*t*t+2*t-24
pol=2*(1+3*a*a*F)-T0*a*(3+a*a*F)
Q=-2*(51*b*b-2*a*b+26*a*a)
W=3*b*b+2*a*b-24*a*a
G=2*a*h**3+6*a*Q*h-3*W*h*h-Q*W
assert s.expand(G.subs({b:a*t,h:1})-a*pol)==0
for v in (a,b,h):
 w=[j for j in (a,b,h) if j!=v]
 I=s.groebner([j.subs(v,1) for j in [G,G.diff(a),G.diff(b),G.diff(h)]],*w,modulus=11)
 assert I.polys[0].as_expr()==1
print('ratio graph smooth quartic at11',s.expand(G))
print('PASS')
