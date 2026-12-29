import sympy as S,json,pathlib,itertools
here=pathlib.Path(__file__).resolve().parent
b,a,q,x,U,V,W=S.symbols('b a q x U V W')
F=b**3+172*b-516;R=a**3+a*a-14*a+8
P=S.Poly(S.resultant(F,R.subs(a,q-b),b),q,domain=S.QQ)
lin=next(t for t in S.subresultants(F,R.subs(a,q-b),b)[::-1]if S.degree(t,b)==1)
bq=S.rem(-lin.subs(b,0)*S.invert(S.Poly(lin,b).nth(1),P.as_expr(),q),P.as_expr(),q)
q0=S.CRootOf(P.as_expr(),0);E=S.QQ.algebraic_field(q0);qq=E.from_sympy(q0)
def efrom(poly):
 v=E.zero
 for c in S.Poly(poly,q).all_coeffs():v=v*qq+E(c)
 return v
bb=efrom(bq);aa=qq-bb
basis=[bb**i*aa**j for i in range(3)for j in range(3)]
def asc(v):return [S.Rational(c)for c in ([E.dom.zero]*(9-len(v.to_list()))+list(v.to_list()))[::-1]]
MB=S.Matrix.hstack(*(S.Matrix(asc(v))for v in basis));mi=MB.inv()
def coords(v):return list(map(str,mi*S.Matrix(asc(v))))
def expr(v):return sum(S.Rational(c)*b**i*a**j for c,(i,j)in zip(coords(v),itertools.product(range(3),repeat=2)))
p=S.Poly.from_list([E.one,-(27-6*bb)/E(25),(27-12*bb+bb*bb)/E(25),-(bb-3)**2/E(25)],x,domain=E)
fac=p.factor_list()[1];assert len(fac)==3 and all(g.degree()==1 for g,m in fac)
rr=[-g.monic().rep.to_list()[1]for g,m in fac]
print('ratios',*[str(expr(v))for v in rr],flush=True)
# exact polynomial ring E0=Q[b,a]/F,R, sigma generator on a.
G=S.groebner([R,F],a,b,domain=S.QQ)
def red(v):return G.reduce(S.expand(v))[1]
alpha1=(-10+a+a*a)/2;alpha2=(8-3*a-a*a)/2
assert red(R.subs(a,alpha1))==0 and red(R.subs(a,alpha2))==0
def sig(v,j):return red(v.subs(a,[a,alpha1,alpha2][j]))
def inv(v):
 bs=[a**j*b**i for i in range(3)for j in range(3)]
 def vec(z):
  P=S.Poly(red(z),a,b);return S.Matrix([P.coeff_monomial(m)for m in bs])
 M=S.Matrix.hstack(*(vec(v*m)for m in bs));sol=M.inv()*vec(1)
 return red(sum(c*m for c,m in zip(sol,bs)))
r=expr(rr[0]);g=-3+4*a+a*a
beta=red(S.Rational(5,4)*(1-r)*inv(g));print('r',r,'beta',beta,flush=True)
assert red(beta*sig(beta,1)*sig(beta,2)-S.Rational(5,8))==0
# Expand product of cyclic pair quadrics, avoiding gigantic multivariate reduction.
def pair(i,orientation):
 n=(orientation+i)%3
 # factors: Y−beta Z, with X_i = sigma^i(U+aV+a² W)
 A=[1,sig(a,(i+1)%3),sig(a*a,(i+1)%3)]
 B=[1,sig(a,(i+2)%3),sig(a*a,(i+2)%3)]
 beta1=sig(beta,n);r1=sig(r,n)
 return [red(A[j]*A[k]-beta1*(A[j]*B[k]+A[k]*B[j])+(1-r1)*beta1*beta1*B[j]*B[k])*(1 if j==k else 2//2) for j in range(3)for k in range(j,3)]
# use generic multiplication for six-term quadratic factors
pairs=[(2,0,0),(1,1,0),(1,0,1),(0,2,0),(0,1,1),(0,0,2)]
def pairpoly(i,orientation=0,reverse=False):
 j=(i+1)%3;k=(i+2)%3
 Y=U+sig(a,j)*V+sig(a*a,j)*W
 Z=U+sig(a,k)*V+sig(a*a,k)*W
 # reverse switches r,beta conjugate order relative to coords
 n=(i if not reverse else -i)%3
 B=sig(beta,n);r1=sig(r,n)
 f=S.Poly(S.expand((Y-B*Z)**2-r1*B*B*Z*Z),U,V,W)
 return {idx:red(c)for idx,c in f.terms()}
def mul(P,Q):
 D={}
 for a,c in P.items():
  for b,d in Q.items():
   k=tuple(i+j for i,j in zip(a,b));D[k]=D.get(k,0)+red(c*d)
 return {k:red(c)for k,c in D.items()}
# To reverse r order with sigma^-1 descent, also reverse X order. It is equivalent to exchanging Y,Z
# in all factors, not simply reversing r order in fixed X frames. Use two cyclic orientations.
def make(eps):
 fs=[]
 for i in range(3):
  j=(i+eps)%3;k=(i+2*eps)%3
  Y=U+sig(a,j)*V+sig(a*a,j)*W;Z=U+sig(a,k)*V+sig(a*a,k)*W
  B=sig(beta,i);r1=sig(r,i)
  fs.append({idx:red(c)for idx,c in S.Poly(S.expand((Y-B*Z)**2-r1*B*B*Z*Z),U,V,W).terms()})
 f=mul(mul(fs[0],fs[1]),fs[2])
 assert all(not c.has(a)for c in f.values())
 expr=sum(c*U**i*V**j*W**k for (i,j,k),c in f.items())
 return expr
out={'r':str(r),'beta':str(beta),'alpha1':str(alpha1),'model_plus':str(make(1)),'model_minus':str(make(-1))}
print('model plus/minus coefficient terms completed',flush=True)
(here/'global_models.json').write_text(json.dumps(out,indent=2)+'\n')
