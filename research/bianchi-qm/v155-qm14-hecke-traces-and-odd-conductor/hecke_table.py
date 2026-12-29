"""Exact good Hecke traces via genus-two point counts; prime labels by q,p,w_mod_p."""
import warnings
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings("ignore",category=SymPyDeprecationWarning)
import csv,math,sys,sympy as s
models={
109:[[6601996184,-1520088296],[16451225616,-1870559904],[31111425660,383495460],[5023587520,1568183120],[-4235256690,299830110],[-625160004,-51831624],[26351339,-4068491]],
989:[[-6556343472,-1088017952],[20877924312,-853526688],[15338716470,-28163730],[3843222390,107523640],[-114287355,32624445],[-117785178,3080322],[-11629737,-290817]]}
bad={109:{2,3,5},989:{2,3,5,7}}
b={109:3,989:5};X=s.symbols('X')
out=csv.writer(sys.stdout,lineterminator='\n');out.writerow(['D','norm','p','w_mod_p_or_inert','N1','Hecke_a','quartic_split','twist_conjugation'])
for D,cs in models.items():
 seq=[]
 for p in s.primerange(2,1500):
  if p in bad[D]:continue
  c=int(s.kronecker_symbol(-D,p))
  if c<0:seq.append((p*p,p,-1))
  else:seq.extend((p,p,r) for r in range(p) if (r*r+D)%p==0)
 seq.sort();seq=seq[:200]
 tab={}
 for q,p,r in seq:
  leg=lambda x:0 if x%p==0 else (1 if pow(x%p,(p-1)//2,p)==1 else -1)
  if r>=0:
   co=[(a+b0*r)%p for a,b0 in cs]
   while co and not co[-1]:co.pop()
   assert len(co) in (6,7)
   f=s.Poly(sum(int(c)*X**k for k,c in enumerate(co)),X,modulus=p)
   assert s.gcd(f,f.diff()).degree()==0
   N=p
   for x in range(p):
    v=0
    for c in co[::-1]:v=(v*x+c)%p
    N+=leg(v)
   N+=1+leg(co[-1]) if len(co)==7 else 1
  else:
   F=[(a%p,b0%p) for a,b0 in cs]
   while F and F[-1]==(0,0):F.pop()
   assert len(F) in (6,7)
   N=q
   for x in range(p):
    for y in range(p):
     u=v=0
     for a,b0 in F[::-1]:
      u,v=(u*x-D*v*y+a)%p,(u*y+v*x+b0)%p
     N+=leg(u*u+D*v*v)
   N+=1+leg(F[-1][0]**2+D*F[-1][1]**2) if len(F)==7 else 1
  assert (q+1-N)%2==0
  a=(q+1-N)//2
  assert a*a<=4*q
  tab[(q,p,r)]=a
 for (q,p,r),a in tab.items():
  # quartic field test outside branch primes and small denominators
  disc=s.discriminant(X**4+2*b[D]*X**3+2*b[D]**2*X**2-4*b[D]**2,X)
  split=''
  if int(disc)%p:
   fs=s.factor_list(s.Poly(X**4+2*b[D]*X**3+2*b[D]**2*X**2-4*b[D]**2,X,modulus=p))[1]
   dd=[f.degree()for f,m in fs];assert all(m==1 for f,m in fs)
   split=int(all((2 if r<0 else 1)%d==0 for d in dd))
   assert split==int((1-a+q)%4==0)
  ccheck=''
  if r>=0 and (q,p,(-r)%p) in tab and p not in (2,5):
   pred=int(s.kronecker_symbol(-10,p))
   assert tab[(q,p,(-r)%p)]==pred*a,(D,p,r,a,pred)
   ccheck=pred
  out.writerow([D,q,p,r,q+1-2*a,a,split,ccheck])
