import sympy as S
for p in S.primerange(11,150):
 p=int(p)
 if p%4==3:
  g=int(S.primitive_root(p));M=p-1
  assert S.legendre_symbol(g,p)==-1
  orders=[int(S.n_order(pow(g,2*e,p),p)) for e in (1,2)]
  kind='split'
 else:
  # Explicit quadratic finite field, and a primitive multiplicative generator.
  d=int(S.primitive_root(p));M=p+1
  def mul(x,y):
   a,b=x;c,e=y
   return ((a*c+d*b*e)%p,(a*e+b*c)%p)
  def pw(x,n):
   z=(1,0)
   while n:
    if n&1:z=mul(z,x)
    x=mul(x,x);n//=2
   return z
  fq=list(S.factorint(p*p-1))
  g=next((a,b) for b in range(1,p) for a in range(p)
         if all(pw((a,b),(p*p-1)//int(q))!=(1,0) for q in fq))
  N=(g[0]**2-d*g[1]**2)%p
  assert S.legendre_symbol(N,p)==-1
  # In PGL2(Fp) the class is scalar iff b=0.
  orders=[next(k for k in range(1,M+1) if pw(g,2*e*k)[1]==0) for e in (1,2)]
  kind='nonsplit'
 assert M%4==2 and all(o==M//2 and 6%o for o in orders)
 print(p,kind,'generator',g,'square orders',orders)
