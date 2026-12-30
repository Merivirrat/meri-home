import sympy as S
A,B,T,Z=S.symbols('A B T Z');i=S.I;delta=2*i+T;dc=2*i-T;h=A*T
G=[-8*(4+3*h),48*B,12*(28-9*h),-16*B,6*(28+9*h),12*B,3*h-4]
S0=sum(G[k]*delta**k*(T+Z)**k*(T-Z)**(6-k) for k in range(7))
out=S.rem(S.expand(-3*dc**3*S0),T*T+6,T)
print("T-dependent?",out.has(T))
coeff=S.Poly(out,Z).all_coeffs()[::-1]
gcd=S.gcd_list([S.Poly(c,A,B,extension=i).content() for c in coeff])
print("coeffs scaled", [S.factor(c) for c in coeff], "gcd",gcd)
# print scaled by common square 24² etc
print("divide576:",[S.simplify(c/576) for c in coeff])
short=[-B+4*i,-9*i*(3*A-B+4*i),-27*(9*A-B+4*i),216*i*(4*A+i),162*(9*A+B+4*i),-324*i*(3*A+B+4*i),-216*(B+4*i)]
for k in range(7):assert S.expand(coeff[k]*6**k/(576*576*4)-short[k])==0
m=1+i;u=S.simplify(-4*i*m/(m*m+3));v=S.simplify(2*i+m*u);a=S.simplify(2*u*(1+u*u));b=S.simplify(2*(3*u*u+1)*v)
print("seed A,B",a,b)
print("seed descended coeffs",[S.simplify(c.subs({A:a,B:b})) for c in short])
for p,iv in [(37,6),(37,31),(41,9),(41,32)]:
  def red(expr):
   re,im=S.expand(expr).as_real_imag(); rw=S.Rational(re);iw=S.Rational(im);return (int(rw.p)*pow(int(rw.q),-1,p)+iv*int(iw.p)*pow(int(iw.q),-1,p))%p
  co=[red(c.subs({A:a,B:b})) for c in short];F=S.Poly(sum(co[k]*Z**k for k in range(7)),Z,modulus=p)
  assert F.degree()==6 and S.gcd(F,F.diff()).degree()==0
  count=sum(1 if (q:=int(F.eval(k))%p)==0 else 2 if pow(q,(p-1)//2,p)==1 else 0 for k in range(p))
  count+=2 if pow(co[-1],(p-1)//2,p)==1 else 0
  print("descended model",p,iv,"coeff",co,"count",count,"a",(p+1-count)//2)
