"""At determinant−1, e4=0 recovers the entire rank8 local polynomial from S1,S2,S3."""
import sympy as S
p=13;X=S.symbols('X');targets=[S.Poly((X*X-p*p)*(X*X-sign*11*X+p*p),X,domain=S.QQ)for sign in (-1,1)]
cyclo=[S.Poly(S.cyclotomic_poly(n,X),X,domain=S.QQ)for n in (1,2,3,4,5,6,8,10,12)]
n=0;accepted=[];distinct=set()
for ln in open('p13_orientation_survivors.txt'):
 r=list(map(int,ln.split()));s1,s2,s3,sign=r[-4:]
 if sign!= -1:continue
 n+=1;t=[s1,s2,s3];e=[1]
 for j in range(1,4):
  z=sum((-1)**(k-1)*e[j-k]*t[k-1]for k in range(1,j+1));assert z%j==0;e.append(z//j)
 e.append(0)
 e+= [-p**(2*k-8)*e[8-k]for k in range(5,9)]
 P=S.Poly(sum((-1)**k*e[k]*X**(8-k)for k in range(9)),X,domain=S.QQ)
 for j,Q in enumerate(targets):
  C,rem=P.div(Q)
  if not rem.is_zero:continue
  C=S.Poly(C.as_expr().subs(X,p*X)/p**4,X,domain=S.QQ)
  N=C
  for f in cyclo:
   while N.rem(f).is_zero:N=N.exquo(f)
  if N.degree()==0:
   accepted.append((r,j,str(P.as_expr()),str(C.as_expr())));distinct.add(str(P.as_expr()));break
print('det− candidates',n,'full factor accepted',len(accepted),'distinct degree8 factors',len(distinct))
for v in accepted[:8]:print(v)
