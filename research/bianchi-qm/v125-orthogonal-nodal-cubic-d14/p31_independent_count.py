import sympy as S,itertools,json,pathlib,numpy as np,math
D=json.loads((pathlib.Path(__file__).resolve().parent/'pair_rank18_control_more.json').read_text());p=D['first']['p'];L=D['first']['lines'];N=D['second']['node'];cf=D['second']['F']
χ=np.array([int(S.legendre_symbol(i,p))for i in range(p)],dtype=np.int8);d=next(i for i in range(2,p)if χ[i]==-1)
def count(f):
 q=p**f
 aa=np.arange(q,dtype=np.int64);u=aa%p;v=aa//p
 prod=np.ones((q,q),dtype=np.int64)
 for a,b,c in L:
  X=(a*u[:,None]+b*u[None,:]+c)%p
  Y=(a*v[:,None]+b*v[None,:])%p
  if f==1:prod=prod*X%p
  else:prod=prod*(X*X-d*Y*Y)%p
 v0=int(np.sum(χ[prod]))
 prod=np.ones(q,dtype=np.int64)
 for a,b,c in L:
  X=(a*u+b)%p;Y=a*v%p
  if f==1:prod=prod*X%p
  else:prod=prod*(X*X-d*Y*Y)%p
 v1=int(np.sum(χ[prod]));v2=int(np.prod([χ[a%p] if f==1 else int(a%p!=0)for a,b,c in L]))
 return v0,v1,v2
S1=sum(count(1));S2=sum(count(2));print('direct norm-character count S1,S2',count(1),count(2),S1,S2)
# second normalization independently via projecting from node on affine X=1; need choose axes U=e_y,V=e_z (N first coord1).
t,x,y,z=S.symbols('t x y z');mons=[(i,j,3-i-j)for i in range(4)for j in range(4-i)];F=sum(c*x**i*y**j*z**k for c,(i,j,k)in zip(cf,mons))
# N + line direction (0,t,1); F(N+w d)=w²(A(w) + ...), roots solve w=−q2/q3 except homogeneous scaling.
w=S.symbols('w');G=S.Poly(F.subs({x:N[0],y:N[1]+w*t,z:N[2]+w},simultaneous=True),w,t,modulus=p)
q2=S.Poly(sum(c*t**j for (i,j),c in G.terms()if i==2),t,modulus=p);q3=S.Poly(sum(c*t**j for (i,j),c in G.terms()if i==3),t,modulus=p)
assert q2.degree()==2 and S.gcd(q2,q3).degree()==0
P2=[N[0]*q3.as_expr(),N[1]*q3.as_expr()-t*q2.as_expr(),N[2]*q3.as_expr()-q2.as_expr()]
P1=[t*t-1,t*(t*t-1),1]
def sign(P):
 Q=S.Poly(S.prod(sum(a*v for a,v in zip(l,P))for l in L),t,modulus=p);c,fac=S.factor_list(Q);assert all(e%2==0 for _,e in fac)
 H=S.Poly(S.prod(f.as_expr()**(e//2)for f,e in fac),t,modulus=p)
 return int(χ[int(c)%p]),int(c)%p,H
eps1,c1,h1=sign(P1);eps2,c2,h2=sign(P2);print('independent normalization signs',eps1,eps2,'squareconstants',c1,c2)
minors=[int(S.Matrix([L[i]for i in T]).det())%p for T in itertools.combinations(range(6),3)];assert all(minors)
det=int(χ[math.prod(minors)%p])*eps1*eps2;T1=S1-p*(eps1+eps2);T2=S2-2*p*p;P=x**4-T1*x**3+(T1*T1-T2)//2*x*x-det*p*p*T1*x+det*p**4
print('det,T1,T2,P',det,T1,T2,P)
assert str(S.expand(P))==D['second']['poly']
Q=S.Poly(S.expand(P.subs(x,p*x)/p**4),x,domain=S.QQ);print('gcd cyclotomic',[(n,S.gcd(Q,S.Poly(S.cyclotomic_poly(n,x),x,domain=S.QQ)).degree())for n in (1,2,3,4,5,6,8,10,12)])
# exact finite geometry independent node projection and pairing
assert h1.eval(1)%p==(-int(h1.eval(-1)))%p and int(h1.eval(1))%p
rt=[]
for g,e in S.factor_list(q2)[1]:
 assert g.degree()==1 and e==1
 rt.append(int(-g.monic().nth(0))%p)
assert len(rt)==2
vv=[int(h2.eval(r))*pow(int(q3.eval(r))%p,-3,p)%p for r in rt]
assert vv[0]==(-vv[1])%p and vv[0]
assert F.subs({x:0,y:0,z:1})%p and (-N[0]**2*(N[0]+N[2])+N[1]**2*N[2])%p
for H in (h1,h2):print('square root degree',H.degree(),'gcd degree',S.gcd(H,H.diff()).degree());assert H.degree() in (8,9) and S.gcd(H,H.diff()).degree()==0
I=S.Poly(F.subs({x:P1[0],y:P1[1],z:P1[2]},simultaneous=True),t,modulus=p);assert I.degree()==9 and S.gcd(I,I.diff()).degree()==0
removed=[]
for r in D['first']['xyz']+D['first']['U']+D['first']['T']:
 if not I.eval(r)%p:
  Pt=[int(q.subs(t,r))%p for q in map(S.sympify,P1)];assert sum(sum(a*b for a,b in zip(li,Pt))%p==0 for li in L)==2
  I=I.exquo(S.Poly(t-r,t,modulus=p));removed.append(r)
assert I.degree()==8
s=S.Poly(P1[1]-N[1]*P1[0],t,modulus=p)*S.invert(S.Poly(P1[2]-N[2]*P1[0],t,modulus=p),I);s=s.rem(I)
def compose(P):
 P=S.Poly(P,t,modulus=p);R=S.Poly(0,t,modulus=p)
 for c in P.all_coeffs():R=(R*s+S.Poly(c,t,modulus=p)).rem(I)
 return R
sc=compose(P2[2]);ratio=(h1*sc**3*S.invert(compose(h2),I)).rem(I);C=(ratio*ratio).rem(I);assert C.degree()==0 and int(C.nth(0))*c1%p==c2
assert χ[int(C.nth(0))%p]==-1
print('p31 exact geometry: nodes opposite, simple 9 branch points each, shared vertex t=',removed,'offbranch intersections',I.degree(),'ratio² nonsquare',int(C.nth(0))%p)
