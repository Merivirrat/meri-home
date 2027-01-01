import itertools,math,hashlib
import sympy as S
X=S.symbols("X")
def B(n):return math.lcm(*(b for b in range(1,2*n*n+1) if S.totient(b)<=n))
assert B(2)==12 and B(4)==120
q=5; n=4; k=2; b=B(n)
P=S.Poly((X**2-X+q)*(X**2+2*X+q),X)
C=S.zeros(n);C[n-1,:]=S.Matrix([[-P.nth(i) for i in range(n)]])
for i in range(n-1):C[i,i+1]=1
I=list(itertools.combinations(range(n),2))
W=S.Matrix([[C.extract(i,j).det() for j in I] for i in I]).charpoly(X).as_poly()
assert C.charpoly(X).as_poly()==P and W.eval(q)==0
for d,R in [(2,W),(4,P)]:
 assert b%d==0
 cuts=[]
 for mul in [d,1]:
  Q=S.Poly(X**(mul*b)-q**(k*mul*b//d),X)
  rem=Q.rem(R);gcd=S.gcd(R,rem)
  res=int(S.resultant(R,rem))*q
  if d==2:assert res==0 and gcd.degree()>0
  else:assert res!=0 and gcd.degree()==0
  cuts.append(res)
  print("d",d,"old" if mul==d else "new","cut bits",abs(res).bit_length(),"SHA256",hashlib.sha256(str(res).encode()).hexdigest())
 if cuts[1]:assert cuts[0]%cuts[1]==0
# Work symbolically with powered roots A,B,C,D, determinants U.
A,C,U=S.symbols("A C U",nonzero=True);B1=U/A;D=U/C
R=(A*C-U)*(A*D-U)*(B1*C-U)*(B1*D-U)
assert S.simplify(R-U**3*(A+B1-C-D)**2)==0
# Inert and ramified reduce to two-root powers AB=U²
B2=U**2/A
assert S.simplify((A-U)*(B2-U)+U*(A+B2-2*U))==0
print("Rank-two identities and sharper synthetic resultant divisibility PASS")
