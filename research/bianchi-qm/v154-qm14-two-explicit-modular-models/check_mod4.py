import ast,collections,hashlib,pathlib,sympy as s
import warnings
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings("ignore",category=SymPyDeprecationWarning)
src=pathlib.Path(__file__).with_name('newforms.109.1-100').read_bytes()
assert hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()=='9cc256f881a0ed972648f9616764116600537f20'
X=s.symbols('X');t=-s.Rational(4,9)
seq=[]
for p in s.primerange(2,2000):
 k=int(s.kronecker_symbol(-109,p))
 seq.extend([(p,p,k)]*(2 if k==1 else 1) if k>=0 else [(p*p,p,k)])
seq.sort()
for ln in src.decode().splitlines():
 v=ln.split(); lab='-'.join(v[:3]); norm=int(v[1].split('.')[0]);a=ast.literal_eval(v[-1]);mis=[];cnt=0
 for (q,p,k),tr in zip(seq,a):
  if p in [2,3] or norm%p==0 or (16*t*(16*t*t+13*t+8)).p%p==0:continue
  f=s.Poly(X**4+6*X**3+18*X**2-36,X,modulus=p);fac=s.factor_list(f)[1];assert all(m==1 for g,m in fac)
  ds=[g.degree()for g,m in fac]; split=all((2 if k<0 else 1)%d==0 for d in ds)
  ind=(1-tr+q)%4==0;cnt+=1
  if split!=ind:mis.append((q,p,tr,ds))
 print(lab,'count',cnt,'mismatches',len(mis),'first',mis[:3])
