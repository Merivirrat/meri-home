import sympy as S
A,B,k,t,X,Z=S.symbols('A B k t X Z')
u=(A-k**2)/2
f=Z**3+A*Z+B
z=u+k*Z+Z**2
rem=S.rem(z*z,f,Z).expand()
c0=rem.coeff(Z,0); c1=rem.coeff(Z,1)
assert S.expand(c1+k**3+A*k+B)==0
s=c0/(2*c1)
# polynomial of squared roots; shift coefficients in Z
a=3*s;b=A+3*s**2;c=B+A*s+s**3
F=X**3-(a*a-2*b)*X**2+(b*b-2*a*c)*X-c*c


C4=-A/27;C6=-B/54
# Chen App. direct family before discriminant twist
aa=C4*t**8+8*C6*t**7+28*C4**2*t**6+56*C4*C6*t**5+(-42*C4**3+112*C6**2)*t**4+56*C4**2*C6*t**3+(252*C4**4-224*C4*C6**2)*t**2+(264*C4**3*C6-256*C6**3)*t+81*C4**5-80*C4**2*C6**2
bb=C6*t**12+12*C4**2*t**11+66*C4*C6*t**10+(44*C4**3+176*C6**2)*t**9+495*C4**2*C6*t**8+792*C4**4*t**7+924*C4**3*C6*t**6+(-2376*C4**5+3168*C4**2*C6**2)*t**5+(-5841*C4**4*C6+6336*C4*C6**3)*t**4+(-1188*C4**6-4224*C4**3*C6**2+5632*C6**4)*t**3+(-4158*C4**5*C6+4224*C4**2*C6**3)*t**2+(-2916*C4**7+4464*C4**4*C6**2-1536*C4*C6**4)*t-1215*C4**6*C6+2240*C4**3*C6**3-1024*C6**5
Ac=-27*aa;Bc=-54*bb

# Clear all denominators first, using s=N/L and its universal low-degree coefficients.
x=S.symbols('x')
p0=S.Poly(S.expand((A**2-6*B*x+3*x**4)-(2*A-3*x**2)**2/3),x)
q0=S.Poly(S.expand(-(B+A*x+x**3)**2-(A**2-6*B*x+3*x**4)*(2*A-3*x**2)/3+2*(2*A-3*x**2)**3/27),x)
N=S.expand(c0); L=S.expand(2*c1)
print('short p(s),q(s)',p0.as_expr(),q0.as_expr(),flush=True)
pnum=S.expand(sum(co*N**ex[0]*L**(2-ex[0]) for ex,co in p0.terms()))
qnum=S.expand(sum(co*N**ex[0]*L**(3-ex[0]) for ex,co in q0.terms()))
for sign in [1,-1]:
 pch=S.expand(Ac.subs(t,sign*k/3))
 qch=S.expand(Bc.subs(t,sign*k/3))
 pp=S.Poly(pnum,A,B,k);pc=S.Poly(pch,A,B,k)
 qq=S.Poly(qnum,A,B,k);qc=S.Poly(qch,A,B,k)
 crp=pp.LC()/pc.LC();crq=qq.LC()/qc.LC()
 print('sign',sign,'exact numerator ratios',crp,crq,pp==crp*pc,qq==crq*qc,flush=True)
 if pp==crp*pc and qq==crq*qc:
  assert crq**2==crp**3
  print('twist factor',(crq/crp)/L,flush=True)
print('z=-9Q/2:',S.expand(z.subs(k,3*t)+S.Rational(9,2)*(t*t-A/S.Integer(9)-S.Rational(2,3)*t*Z-S.Rational(2,9)*Z**2))==0,flush=True)
