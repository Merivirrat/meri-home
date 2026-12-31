"""Exact symbolic identities for the QM10 projective mod-3 inverse."""
import sympy as S
x,s,X,t,y,U,h,theta,a,w,alpha,d,u,R,b,c,l,e=S.symbols('x s X t y U h theta a w alpha d u R b c l e')
q=lambda X:3*X**2-2*X+3
Q=lambda X:9*X**4+6*X**3-5*X**2+6*X+9
F=lambda h:27*h*h+46*h+27
assert S.expand(Q(X)*q(X)-F(X**3))==0
T=(6*x-6)**3/((x+1)**2*(9*x*x-10*x+17))
assert S.cancel(108/T.subs(x,1+2/s)-4-(2*s*s+3*s+3)**2/s)==0
check=S.expand(16*((2*s*s+3*s+3)**2-y*s)).subs(s,(X-3)/4)
# actual scalar: 16*(...) gives X^4/4... normalize to monic
check=S.Poly(S.expand(check),X).monic().as_expr()
P=X**4+30*X**2-16*y*X+225+48*y
assert S.expand(check-P)==0
# generic depressed quartic U=(r1+r2)^2 resolvent
# if P=x^4+p x²+q x+r, U³+2p U²+(p²-4r)U-q².
res=U**3+60*U**2-192*y*U-256*y**2
# express t=8h/(1+h)^2 and y=108/t−4, U=4 Q(theta)/theta²,
# check on h=theta^3
yt=108/(8*theta**3/(1+theta**3)**2)-4
Ut=4*Q(theta)/theta**2
assert S.cancel(res.subs({y:yt,U:Ut},simultaneous=True))==0
assert S.cancel(8*h/(1+h)**2-27+F(h)/(1+h)**2)==0
assert S.cancel(4-2*8*h/(1+h)**2-(2*(h-1)/(h+1))**2)==0
assert S.resultant(theta**3-d,q(theta*u),theta)==F(d*u**3)
# verify six geometric branch roots distinct: q(X) and q(omega X)
# over omega²+omega+1, no shared root.
om=S.symbols('om')
re=S.resultant(q(X),q(om*X),X);assert S.rem(re,om**2+om+1,om)!=0
# D43 exact reduction using theta³=2, s²=-43, a=(s+1)/2.
def rem2(v,P1,P2,z1,z2):
    return S.rem(S.rem(S.expand(v),P1,z1),P2,z2)
delta=1-3*(s+1)/2+4*theta**2-4*theta
Q0=3*theta**2+2*theta+3
# δ/(-Q0)=(3/(2(1+θ))+s(1+θ)/(2Q0))²
num=S.expand(-4*delta*(1+theta)**2*Q0-(3*Q0+s*(1+theta)**2)**2)
assert rem2(num,theta**3-2,s*s+43,theta,s)==0
# D43 cubic resolvent via generic coefficients
def res4(b,c,l,e):return R**3-c*R**2+(b*l-4*e)*R+4*c*e-l*l-b*b*e
x43=res4(a-2,-3,-a-1,1)
assert S.rem(x43-(R**3+3*R**2+9*R+5),a*a-a+11,a)==0
assert S.rem((R**3+3*R**2+9*R+5).subs(R,theta**2-theta-1),theta**3-2,theta)==0
# D228
assert S.expand((U+1)*(U**2+15*U+57)-(U**3+16*U**2+72*U+57))==0
assert S.rem(19*(27+21*s)-(-15-s)*(3-4*s)**2,s*s+3,s)==0
assert S.rem(-q(-3*((-1+s)/2))-(27+21*s)/2,s*s+3,s)==0
assert F(-2)==43 and F(-27)==57*18**2
# norm-alpha and S-unit substitution formula (trace and norm)
assert S.expand((alpha-50)*(alpha+4)-54*alpha*h).subs(alpha**2,(54*h+46)*alpha+200).expand()==0
print("PASS exact Hecke changes of coordinates, quartic resolvents, norm identities, D43/D228 squares, and S-unit identity")
print("star t D43",S.Rational(8*(-2),(1-2)**2),"D228",S.Rational(8*(-27),(1-27)**2))
