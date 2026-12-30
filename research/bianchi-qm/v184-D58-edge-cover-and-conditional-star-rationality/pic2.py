import sympy as S
s,U,r=S.symbols("s U r")
data=[
 (62,-64*s**4-99*s**3-90*s*s-43*s-8,(8,5,-19)),
 (69,-243*s**4+1268*s**3-666*s*s-2268*s-2187,(27,-81,5)),
 (94,-8*s**4+69*s**3-234*s*s+381*s-256,(8,-21,3)),
 (51,-(s+3)*(243*s**3+235*s*s-31*s+1),None),
 (39,-(s*s-s+1)*(7*s*s-23*s+19),None),
 (55,-(s*s-s+3)*(3*s*s+s+1),None),
 (35,-(s+7)*(7*s**3+51*s*s+197*s+1),None)]
for D,f,Mdata in data:
 A,B,C,Dd,E=S.Poly(f,s).all_coeffs()
 I=12*A*E-3*B*Dd+C*C;J=72*A*C*E+9*B*C*Dd-27*A*Dd*Dd-27*B*B*E-2*C**3
 print(D," I/J ",I,J," short", -27*I,-27*J)
 if Mdata:
  a,b,c=Mdata;lam=a*a+b*c;M=(a*s+b)/(c*s-a);assert S.cancel(f.subs(s,M)*(c*s-a)**4-lam**2*f)==0
  assert S.cancel(M.subs(s,M)-s)==0
  print("det", -lam,"fixed",S.factor(M-s))
  if lam>0:
   m=s*s-U*s+(a*U+b)/c
   W=S.factor(S.rem(f*S.invert((c*s-a)**2,m,s),m,s))
   print("invariant W²",W,"disc",S.discriminant(W,U))
