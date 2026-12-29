"""Full Euler-factor tests at inert-K degree-one F0 places, using proved determinant."""
import sympy as S,numpy as np,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'global_models.json').read_text());b,U,V,W=S.symbols('b U V W');F=S.Poly(S.sympify(D['model_minus']),U,V,W)
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
def mod(q,p):
 q=S.Rational(q);return int(q.p)%p*pow(int(q.q)%p,-1,p)%p
def count(p,B,leg):
 co=np.zeros((7,7),dtype=np.int64)
 for i in range(7):
  for j in range(7-i):co[i,j]=mod(F.coeff_monomial(U**i*V**j*W**(6-i-j)).subs(b,B),p)
 x=np.arange(p,dtype=np.int64)
 vp=[np.ones(p,dtype=np.int64)]
 for i in range(6):vp.append(vp[-1]*x%p)
 a=np.array([sum(co[i,j]*vp[j]for j in range(7-i))%p for i in range(7)])
 val=np.zeros((p,p),dtype=np.int64)
 for i in range(7):val=(val*x[None,:]+a[6-i,:,None])%p
 S1=int(leg[val].sum());inf=np.zeros(p,dtype=np.int64)
 for i in range(7):inf=(inf*x+co[6-i,i])%p
 return S1+int(leg[inf].sum())+int(leg[co[6,0]])
def target(p,leg):
 # in Fp(w), w²=-19. One vector of p² values; norm via conjugation.
 x=np.tile(np.arange(p,dtype=np.int64),p);y=np.repeat(np.arange(p,dtype=np.int64),p)
 A=np.zeros(p*p,dtype=np.int64);B=A.copy()
 for a,b in reversed(pairs):
  A,B=(A*x-19*B*y+2*a)%p,(A*y+B*x+2*b)%p
 c,d=pairs[-1]
 n=p*p+1+int(leg[(A*A+19*B*B)%p].sum())+int(leg[(4*(c*c+19*d*d))%p])
 assert (p*p+1-n)%2==0
 return (p*p+1-n)//2
lim=int(sys.argv[1])if len(sys.argv)>1 else 1000
ok=bad=0
for p in S.primerange(11,lim):
 if p in [19,43] or S.legendre_symbol(-19,p)!=-1:continue
 bs=[b for b in range(p)if (b**3+172*b-516)%p==0]
 if not bs:continue
 leg=np.full(p,-1,dtype=np.int64);leg[0]=0;leg[np.arange(1,p,dtype=np.int64)**2%p]=1
 target_a=target(p,leg)
 for B in bs:
  s=count(p,B,leg);t=(s-2*p)*int(leg[-43%p]);match=t==target_a
  ok+=match;bad+=not match
  print(p,B,'a_p2',target_a,'S1',s,'twisted t',t,'PASS' if match else 'FAIL',flush=True)
print('full inert-K Euler factor tests',ok,bad,flush=True)
