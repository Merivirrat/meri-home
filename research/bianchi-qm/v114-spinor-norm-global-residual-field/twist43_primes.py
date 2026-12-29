"""Finite degree-one tests of global triangle norm model, no global proof."""
import sympy as S,numpy as np,json,pathlib,sys
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'global_models.json').read_text())
b,U,V,W=S.symbols('b U V W')
F=S.Poly(S.sympify(D['model_minus']),U,V,W)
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
 S1=int(leg[val].sum())
 inf=np.zeros(p,dtype=np.int64)
 for i in range(7):inf=(inf*x+co[6-i,i])%p
 return S1+int(leg[inf].sum())+int(leg[co[6,0]])
def target(p,ws,leg):
 x=np.arange(p,dtype=np.int64)
 ts=[]
 for w in ws:
  vals=[2*(a+b*w)%p for a,b in pairs]
  y=np.zeros(p,dtype=np.int64)
  for v in vals[::-1]:y=(y*x+v)%p
  n=p+1+int(leg[y].sum())+int(leg[vals[-1]])
  ts.append((p+1-n)//2)
 return ts[0]*ts[1]
lim=int(sys.argv[1])if len(sys.argv)>1 else 500
ok=bad=0;ps=set()
for p in S.primerange(5,lim):
 if p in [5,7,19,43]:continue
 ws=[w for w in range(p)if (w*w+19)%p==0]
 if len(ws)!=2:continue
 bs=[b for b in range(p)if (b**3+172*b-516)%p==0]
 if not bs:continue
 leg=np.full(p,-1,dtype=np.int64);leg[0]=0
 leg[np.arange(1,p,dtype=np.int64)**2%p]=1
 t=target(p,ws,leg);pred=t*int(leg[(-43)%p])
 for B in bs:
  try:S1=count(p,B,leg)
  except ValueError:continue
  axis=[e for e in [-2,0,2]if S1-p*e==pred]
  if axis:ok+=1
  else:bad+=1
  ps.add(p)
  print(p,B,t,pred,S1,axis,'PASS' if axis else 'FAIL',flush=True)
print('tests',ok,bad,'primes',len(ps),flush=True)
