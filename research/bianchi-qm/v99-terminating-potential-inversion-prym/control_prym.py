import sympy as S
t,l,X,Y=S.symbols('t l X Y')
# Pair L1,L5 (intersection (6,0)) in v88 rational control.
N=3*(3*t-1)*(115*t-9);D=(9*t+1)*(1083*t-73)
lam=S.cancel(N/D);crit=S.factor(S.discriminant(N-l*D,t))
r1=S.Rational(-2,25);r2=S.Rational(-242,841);u5=S.Rational(-27,73);u6=S.Rational(115,1083)
assert S.expand(crit-144*(25*l+2)*(841*l+242))==0
assert len(set([r1,r2,u5,u6,0,1]))==6
assert S.cancel(lam.subs(t,0)-u5)==0 and S.limit(lam,t,S.oo)==u6
E=S.factor(crit*(l-u5)*(l-u6))
F=S.factor((N-u5*D)*(N-u6*D))
d=S.factor(S.diff(N,t)-lam*S.diff(D,t))
assert S.cancel(d*d-crit.subs(l,lam))==0
assert S.cancel(d*d*F/D**2-E.subs(l,lam))==0
print('lambda',lam,'critical roots',r1,r2,'branch values',u5,u6)
print('E quartic',E);print('Eprime cubic',F);print('pi: l=lambda(t), y=d(t)*v/D(t), d',d)
# Weierstrass coordinates with origin at r1: x=1/(l-r1), y'=y*x^2.
g=S.factor(X**4*E.subs(l,r1+1/X));A=S.Poly(g,X).LC()
# xw=A*x,yw=A*y', so monic.
w=S.factor(A*A*g.subs(X,X/A))
print('monic cubic',w,'A',A)
M=S.factor(A/(r2-r1));print('kernel point M',M)
assert w.subs(X,M)==0
for label,ell in [('s12',S.oo),('s13',S.Integer(1)),('s14',S.Integer(0))]:
 xx=0 if ell==S.oo else S.factor(A/(ell-r1))
 print(label,'x',xx,'y²',S.factor(w.subs(X,xx)))
# Explicit halving of 2-torsion via the monic cubic, using the known
# x(P)-e_j square criterion over Qbar (four halves).
rr=S.solve(w,X);print('2-torsion x',rr)
k0=S.factor((u5-r1)/(u5-r2));fX=S.factor(k0*(l-r2)/(l-r1));kap=S.factor(fX.subs(l,u6))
def xL(ell):return k0 if ell==S.oo else S.factor(fX.subs(l,ell))
print('Legendre: Y²=X(X-1)(X-kappa), kappa',kap,'X(l)',fX)
for label,ell in [('s12',S.oo),('s13',1),('s14',0)]:
 xx=xL(ell);print(label,'X',xx,'Y²',S.factor(xx*(xx-1)*(xx-kap)))
# Q halves M=(0,0) satisfy X²=kappa; choose sign of square root etc.
print('Q half-M satisfies X_Q²=kappa')
assert kap not in [0,1]
