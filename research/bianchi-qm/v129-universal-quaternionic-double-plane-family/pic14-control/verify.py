"""Check all branch regularity conditions modulo 7 and the rank-14 certificate."""
import sympy as s,json,pathlib
from itertools import product
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'pic14.json').read_text());r=D['control'];p=r['p']
t,x,y,z,X=s.symbols('t x y z X')
def q(c):return sum(a*b for a,b in zip(c,(x*x,x*y,x*z,y*y,y*z,z*z)))
C=q(r['C']);E=q(r['D'])
for Q in (C,E):
 A=s.hessian(Q,(x,y,z));assert A.det()%p!=0
H=s.Poly(E.subs({x:t,y:t*t,z:1},simultaneous=True),t,modulus=p)
assert H.degree()==4 and s.gcd(H,H.diff()).degree()==0
print('conic intersection polynomial (degree4 and squarefree)',H.as_expr())
L=[s.Matrix(v)for v in r['lines']]
for l in L:
 for Q in (C,E):
  A=s.hessian(Q,(x,y,z));assert int((l.T*A.adjugate()*l)[0])%p!=0
  print('dual tangency test',int((l.T*A.adjugate()*l)[0])%p)
 lh=s.Poly(l[0]*t+l[1]*t*t+l[2],t,modulus=p)
 assert s.gcd(H,lh).degree()==0
P=L[0].cross(L[1]);assert any(int(c)%p for c in P)
for Q in (C,E):assert int(Q.subs(dict(zip((x,y,z),P))))%p!=0
print('all 13 branch intersections geometrically distinct; smooth K3 resolution at 7')
# Use the output of count.cpp directly; exact trace reconstruction.
tr=D['traces'];e=[1]
for n in range(1,5):
 v=sum((-1)**(k-1)*e[n-k]*tr[k-1]for k in range(1,n+1));assert v%n==0;e.append(v//n)
assert e[4]!=0 # reciprocity forces det+1 for normalized orthogonal matrix
e.extend([p**(2*k-8)*e[8-k]for k in range(5,9)])
P=sum((-1)**k*e[k]*X**(8-k)for k in range(9));assert str(P)==D['polynomial']
Q=s.Poly(P.subs(X,p*X)/p**8,X,domain=s.QQ)
# phi(n)<=8 implies n<=30 (elementary list; n<=50 enough).
ns=[1,2,3,4,5,6,7,8,9,10,12,14,15,16,18,20,24,30]
assert ns==[n for n in range(1,100)if s.totient(n)<=8]
assert all(s.gcd(Q,s.Poly(s.cyclotomic_poly(n,X),X,domain=s.QQ)).degree()==0 for n in ns)
print('Frobenius polynomial',P,'; normalized no cyclotomic factor; geometric Picard=14')
