import sympy as S
x=S.symbols('x')
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
for p,w in [(199,58),(199,141),(947,270),(947,677)]:
 assert (w*w+19)%p==0
 f=S.Poly(sum((a+b*w)%p*x**i for i,(a,b) in enumerate(pairs)),x,modulus=p)
 assert f.degree()==6 and f.gcd(f.diff()).degree()==0
 fac=f.factor_list()[1]
 # Independent root counts in Fp and Fp² via Frobenius gcd;
 # compute x^p mod f by binary powering, no factoring needed.
 def powmod(g,n):
  r=S.Poly(1,x,modulus=p)
  while n:
   if n&1:r=(r*g).rem(f)
   g=(g*g).rem(f);n//=2
  return r
 X=S.Poly(x,x,modulus=p)
 r1=(powmod(X,p)-X).gcd(f).degree()
 r2=(powmod(X,p*p)-X).gcd(f).degree()
 assert r2==6 and r1 in [2,6]
 print(p,w,'fixed roots',r1,'p² roots',r2,'factor degrees',[g.degree() for g,m in fac])
