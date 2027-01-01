import itertools,math,hashlib
import sympy as S
X=S.symbols("X")
def B(n):return math.lcm(*(b for b in range(1,2*n*n+1) if S.totient(b)<=n))
assert B(2)==12 and B(4)==120
q=5;n=4;k=2
P=S.Poly((X**2-X+q)*(X**2+2*X+q),X)
C=S.zeros(n);C[n-1,:]=S.Matrix([[-P.nth(i) for i in range(n)]])
# Standard companion with last row coefficients and superdiagonal 1.
for i in range(n-1):C[i,i+1]=1
assert C.charpoly(X).as_poly()==P
I=list(itertools.combinations(range(n),2))
W=S.Matrix([[C.extract(i,j).det() for j in I] for i in I]).charpoly(X).as_poly()
assert W.degree()==6 and W.eval(q)==0
print("B_2",B(2),"B_4",B(4),"P",P.as_expr())
print("d=2 exterior square",S.factor(W.as_expr()))
for d,R in [(2,W),(4,P)]:
 Q=S.Poly(X**(d*B(n))-q**(k*B(n)),X)
 rem=Q.rem(R)
 gcd=S.gcd(R,rem)
 res=int(S.resultant(R,rem))*q
 if d==2:assert res==0 and gcd.degree()>0
 else:assert res!=0 and gcd.degree()==0
 print("d",d,"gcd degree",gcd.degree(),"cut bits",abs(res).bit_length(),"SHA256",hashlib.sha256(str(res).encode()).hexdigest())
print("Synthetic algebraic check PASS")
