import sympy as S
# D=(d,-p), d a nonsquare unit generating the unramified
# quadratic field (d=5 at p=2).  This is the presentation
# with z²=-p used in the proof; z and e anticommute.
for p,d in [(2,5),(3,2),(5,2),(7,3)]:
 s=S.sqrt(-p)
 e=S.Matrix([[0,d],[1,0]]);z=S.diag(s,-s);I=S.eye(2)
 assert e*e==d*I and z*z==-p*I and e*z==-z*e
 B=[I,e,z,e*z]
 # Right-module graph=j identity between the two row modules.
 phi=S.Matrix([[0,0,-p,0],[0,0,0,p],[1,0,0,0],[0,-1,0,0]])
 assert phi**2==-p*S.eye(4)
 N=S.Matrix([[1,-1,s,-s],[-1,d,s,-d*s]]) # row difference
 F=S.Matrix.hstack(*N.nullspace())
 assert F.shape==(4,2) and N*F==S.zeros(2,2)
 assert N*phi*F!=S.zeros(2,2)
 # Rational endomorphisms commuting phi, preserving graph.
 X=S.Matrix(4,4,S.symbols('x0:16',real=True));vs=list(X)
 eqs=list(X*phi-phi*X)
 for v in N*X*F:
  a,b=S.expand(v).as_real_imag()
  eqs += [S.simplify(a),S.simplify(b/S.sqrt(p))]
 Z,_=S.linear_eq_to_matrix(eqs,vs)
 assert all(v.is_Rational for v in Z)
 r=Z.rank()
 assert 16-r==4
 print("p",p,"unramified generator square",d,"phi²", -p,"graph rank",F.rank(),"nonstable",True,"filtered commutant dimension",16-r)
print("Exact local filtered-isocrystal algebra check PASS")

# A second explicit splitting over L=Qp(sqrt(p)) using a
# nonsquare unit which is a rational sum a²+b²:
for p,a,b in [(2,1,2),(3,1,1),(5,1,1),(7,1,2)]:
 d=a*a+b*b;s=S.sqrt(p);c=b/s
 z=S.Matrix([[0,-p],[1,0]])
 e=S.Matrix([[a,p*c],[c,-a]])
 I=S.eye(2);assert e*e==d*I and z*z==-p*I and e*z==-z*e
 B=[I,e,z,e*z]
 phi=S.Matrix([[0,0,-p,0],[0,0,0,p],[1,0,0,0],[0,-1,0,0]])
 N=S.Matrix([[B[k][1,l] for k in range(4)] for l in range(2)])
 F=S.Matrix.hstack(*N.nullspace())
 assert F.shape==(4,2) and (N*F).applyfunc(S.simplify)==S.zeros(2,2)
 assert (N*phi*F).applyfunc(S.simplify)!=S.zeros(2,2)
 X=S.Matrix(4,4,S.symbols('x0:16',real=True));vs=list(X);eqs=list(X*phi-phi*X)
 for v in N*X*F:
  u=S.expand(S.radsimp(v))
  a0=u.coeff(s,0);a1=u.coeff(s,1)
  assert S.simplify(u-a0-a1*s)==0
  eqs.extend([a0,a1])
 Z,_=S.linear_eq_to_matrix(eqs,vs)
 assert all(v.is_Rational for v in Z)
 assert 16-Z.rank()==4
 print("p",p,"positive sqrt local base",d,"nonstable line",True,"filtered commutant dimension",16-Z.rank())
print("Second explicit ramified squareclass check PASS")
