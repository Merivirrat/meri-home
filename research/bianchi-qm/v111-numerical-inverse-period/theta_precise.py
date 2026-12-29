"""Higher-precision theta sums for selected quotient using exact lattice changes."""
import mpmath as mp, numpy as np, pathlib,json,sys,itertools,math
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'periods.json').read_text())
mp.mp.dps=D['dps']
from fractions import Fraction
P=mp.matrix([[mp.mpc(*c)for c in row]for row in D['periods']])
Pp=mp.matrix(4,8)
for i in range(2):
 for j in range(4):Pp[i,j]=P[i,j];Pp[i+2,j+4]=mp.conj(P[i,j])
def mm(M):
 return mp.matrix([[mp.mpf(Fraction(str(v)).numerator)/Fraction(str(v)).denominator for v in r]for r in M])
data=json.loads((here/'quotient_periods.json').read_text())
k=int(sys.argv[1])if len(sys.argv)>1 else 2;eps=int(sys.argv[2])if len(sys.argv)>2 else 1
item=next(x for x in data if x['k']==k and x['eps']==eps)
PP=Pp*mm(item['N'])*mm(item['C']);Z=PP[:,:4]**-1*PP[:,4:]
err=max(abs(Z[i,j]-Z[j,i])for i in range(4)for j in range(4));print('Z symmetry',mp.nstr(err,8),flush=True)
assert err<mp.mpf('1e-100')
labels={'123':'1111','124':'0011','125':'0010','134':'0001','135':'0000','145':'1100','234':'1001','235':'1000','245':'0100','345':'0110'}
Y=np.array([[float(Z[i,j].imag)for j in range(4)]for i in range(4)])
R=np.linalg.cholesky(Y).T
Rmax=mp.mp.dps*math.log(10)/math.pi+12
def pts(aa):
 v=np.zeros(4,dtype=int)
 def rec(i,left):
  if i<0:yield tuple(map(int,v));return
  z=R[i,i+1:]@v[i+1:]/2;s=math.sqrt(max(left,0))
  lo=math.ceil((-s-z)*2/R[i,i]-1e-9);hi=math.floor((s-z)*2/R[i,i]+1e-9)
  for q in range(lo,hi+1):
   if (q-aa[i])%2:continue
   v[i]=q;rr=R[i,i]*q/2+z
   rem=left-rr*rr
   if rem>=-1e-8:yield from rec(i-1,rem)
 yield from rec(3,Rmax)
from functools import lru_cache
@lru_cache(None)
def diag(i,q):return mp.exp(mp.pi*1j*Z[i,i]*q*q/4)
@lru_cache(None)
def cross(i,j,q):return mp.exp(mp.pi*1j*Z[i,j]*q/2)
phases=[mp.mpc(1),mp.mpc(1j),mp.mpc(-1),mp.mpc(-1j)]
T={}
for ab in {v[:2]for v in labels.values()}:
 a=[int(x)for x in ab];aa=a+[-x for x in a]
 labs=[lab for lab,bits in labels.items()if bits[:2]==ab]
 bvec={lab:[int(x)for x in labels[lab][2:]]+[-int(x)for x in labels[lab][2:]]for lab in labs}
 sums={lab:mp.mpc(0)for lab in labs};cnt=0
 for q in pts(aa):
  # pair ±n since all chars half integers; exact symmetry.
  if q < tuple(-x for x in q):continue
  v=mp.mpc(1)
  for i in range(4):v*=diag(i,q[i])
  for i in range(4):
   for j in range(i+1,4):v*=cross(i,j,q[i]*q[j])
  mult=1 if not any(q)else 2
  for lab in labs:
   phase=sum(x*y for x,y in zip(q,bvec[lab]))%4
   # exp(2πi*(q/2)*(beta/2))=i^dot
   if phase%2:continue # even when q shifted and ab·bb even; odd cancels
   sums[lab]+=mult*v*phases[phase]
  cnt+=1
 print('ab',ab,'terms',cnt,flush=True)
 for lab,v in sums.items():T[lab]=v*v
r=T['145']/T['124'];w=T['235']/T['124'];e=T['234']/T['124'];b=T['135']/T['124'];Delta=w-r
pol=[r*w*(1+Delta),2*e*r+(1+w)*Delta*e-Delta*r-b*Delta**2,e*(e-Delta)]
roots=mp.polyroots(pol,maxsteps=1000)
out=[]
for a in roots:
 u=(e+a*r)/Delta
 v=(u,u+a*r,u+a,u+a*(1+w))
 print('branch',*[mp.nstr(t,40)for t in v],flush=True)
 out.append([[mp.nstr(t.real,mp.mp.dps),mp.nstr(t.imag,mp.mp.dps)]for t in v])
(here/f'theta_precise_{k}_{eps}.json').write_text(json.dumps({'k':k,'eps':eps,'dps':mp.mp.dps,'values':out},indent=2)+'\n')
