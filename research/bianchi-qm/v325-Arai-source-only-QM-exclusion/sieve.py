"""Derived QM exclusion only. The pinned source rows remain private."""
from pathlib import Path
import hashlib,json,math
from sympy import primerange,kronecker_symbol,factorint
DSETS={
-15:([3,5,7,11,13],True),-20:([2,5,11,13,17,19,31,71],False),
-23:([5,7,11,17,23],False),-24:([2,3,13,17,19,23,47,71],True),
-31:([3,11,13,17,23,31],False),-35:([2,5,7,19,31,107],True),
-39:([3,7,13,17,19,23],True),-40:([2,3,5,17,29,71],True),
-47:([5,11,23,47],False),-51:([2,3,7,17,47],True)}
SRC={-15:('15','1000','e08575f2889fd313554edc7dd6e69efe634b9bda'),-20:('5','1000','f8b3125c19d9d3627dd82d77d03f4124bdd5920d'),-23:('23','3000','d3a38fe5298568b1457731757ad32ec07ce7ef08'),-24:('6','1000','c5d811d83ef42581aa6201491247eb3deb7a8d14'),-31:('31','5120','e8184ca38685d359c49a0d0cbdd11a3147bdd66e'),-35:('35','1000','439f4126db1615338fc04fe402828c0783eb3cb9'),-39:('39','1000','6ad043770d2ad0951b5a05b6ca1eec8834f68572'),-40:('10','1000','4ac1e5c356db780b28d64dcfcc2f396955f353ac'),-47:('47','1000','5635c48a320f94d0009a85efa3f61f1c8c52b984'),-51:('51','1000','6eea9b9d4041d00f8d93ae7a99ba75ffc2fbfe3b')}
def order(D):
 out=[]
 for p in primerange(2,3001):
    c=kronecker_symbol(D,p);out.extend([(p,p)]*(1 if c==0 else 2) if c>=0 else [(p*p,p)])
 return sorted(out)[:100]
def square_local(n,p):
 if n==0:return False
 v=0
 while n%p==0:n//=p;v+=1
 if v%2:return False
 return n%8==1 if p==2 else pow(int(n%p),(p-1)//2,p)==1
def run(D):
 P,uncond=DSETS[D];slug,end,sha=SRC[D];n='newforms.'+slug+'.1-'+end
 b=(Path('private')/n).read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 o=order(D);cert=[];poss=[];tot=0;rational=0
 hsave=0; both=0; cut=0; nolevel=0
 for l in b.decode().splitlines():
    w=l.split()
    if w[-2]!='x':continue
    rational+=1
    if w[5]!='0' or w[6]!='0':continue
    N=int(w[1].split('.')[0]);tag='-'.join(w[:3]);a=json.loads(w[-1])
    assert all(isinstance(t,int) for t in a)
    tot+=1
    probes=tuple((i+1,q,p,a[i]) for i,(q,p) in enumerate(o) if i<len(a) and N%p!=0)
    assert all(t*t<=4*q for _,q,p,t in probes)
    witnesses=[]
    for ell in P:
        z=next(((j,q,p,t) for j,q,p,t in probes if ell!=p and square_local(t*t-4*q,ell)),None)
        if z:witnesses.append((ell,*z))
    rem=[ell for ell in P if ell not in {z[0] for z in witnesses}]
    level=any(v==1 for v in factorint(N).values())
    cut+=len(rem)<2;nolevel+=level;both+=level and len(rem)<2
    if len(rem)>=2 and not level:poss.append((tag,rem,witnesses))
    else:cert.append((tag,rem,witnesses,level))
 dig=hashlib.sha256(json.dumps(cert,separators=(',',':')).encode()).hexdigest()
 print(D,'unconditional cut' if uncond else 'ERH cut','rational',rational,'genuine',tot,'QM-excluded by Arai+Frob',cut,'level',nolevel,'both',both,'remaining',len(poss),'digest',dig)
 for row in poss[:8]:print('remaining sample',row[0],row[1])
 return tot,len(cert),len(poss)
print('total',tuple(map(sum,zip(*(run(D) for D in DSETS)))))
