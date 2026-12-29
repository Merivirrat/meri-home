"""Necessary mod-p trace sieve on a restricted two-conic/two-line family.
All candidates so far are required to have good reduction at the test places; a failure of regularity is excluded from the restricted search, not a global obstruction.
"""
import numpy as np,itertools,math,pathlib,json,sympy as S
here=pathlib.Path(__file__).resolve().parent
# rational-integer coefficients for two lines with primitive directions, normalized sign
Ls=[]
for abc in itertools.product(range(-3,4),repeat=3):
 if not any(abc) or next(a for a in abc if a)<0 or math.gcd(*abc)!=1:continue
 Ls.append(abc)
lines=np.array(Ls,dtype=np.int64)
tests=[(13,12,11),(29,10,-43),(31,29,-7),(37,15,-5),(41,2,-20),(53,52,1),(59,4,16)]
ls=list(range(-10,11))
pair=np.array(list(itertools.combinations(range(len(Ls)),2)),dtype=np.int64)
cand=np.array([(l,i,j)for l in ls for i,j in pair],dtype=np.int64)
print('line directions',len(Ls),'lambda',len(ls),'total',len(cand),flush=True)
t=S.symbols('t')
def adj(A):return np.array([np.cross(A[1],A[2]),np.cross(A[2],A[0]),np.cross(A[0],A[1])]).T
def run(cand,p,b,tgt):
 h=(181+3*b+b*b)*pow(9,-1,p)%p
 A=-(4*h+2)%p;B=40*h*pow(3,-1,p)%p;C0=(1-4*h)%p
 Z=S.Poly(t**4+A*t*t+B*t+C0,t,modulus=p)
 assert S.gcd(Z,Z.diff()).degree()==0
 X=np.repeat(np.arange(p),p);Y=np.tile(np.arange(p),p);Zz=np.ones(p*p,dtype=np.int64)
 P=np.vstack([np.column_stack((X,Y,Zz)),np.column_stack((np.ones(p,dtype=np.int64),np.arange(p),np.zeros(p,dtype=np.int64))),[0,1,0]])
 xx,yy,zz=P.T;cv=(yy*zz-xx*xx)%p;dv=(yy*yy+A*xx*xx+B*xx*zz+C0*zz*zz)%p
 qr=np.zeros(p,dtype=np.int8);qr[1:]=-1
 for q in range(1,p):qr[q*q%p]=1
 char=qr[lines@P.T%p].astype(np.int64)
 # C's twice-symmetric Gram
 AC=np.array([[-2,0,0],[0,0,1],[0,1,0]],dtype=np.int64)
 linegood=[]
 for l in lines:
  a,b0,c=map(int,l)
  g=S.Poly(b0*t*t+a*t+c,t,modulus=p)
  ok=S.gcd(Z,g).degree()==0 and int(l@adj(AC)@l)%p!=0
  linegood.append(ok)
 linegood=np.array(linegood,dtype=bool)
 keep=[]; bad=0; mismatch=0
 for la in np.unique(cand[:,0]):
  test=cand[cand[:,0]==la];ii=test[:,1];jj=test[:,2]
  AD=np.array([[2*(A-la),0,B],[0,2,la],[B,la,2*C0]],dtype=np.int64)%p
  if np.dot(AD[0],np.cross(AD[1],AD[2]))%p==0:
   bad+=len(test);continue
  lg=linegood&(np.einsum('ij,ij->i',lines@adj(AD),lines)%p!=0)
  PP=np.cross(lines[ii],lines[jj])%p;px,py,pz=PP.T
  cval=(py*pz-px*px)%p;dval=(py*py+A*px*px+B*px*pz+C0*pz*pz+la*cval)%p
  good=lg[ii]&lg[jj]&(cval!=0)&(dval!=0)
  bad+=int((~good).sum());test=test[good];ii=ii[good];jj=jj[good]
  if not len(test):continue
  weights=qr[cv]*qr[(dv+la*cv)%p]
  # exact integral sum, no float
  if len(test)>5000:
   ss=((char*weights)@char.T)[ii,jj]
  else:
   ss=np.einsum('ij,ij,j->i',char[ii],char[jj],weights,dtype=np.int64)
  ok=(ss%p==tgt%p)|(ss%p==(-tgt)%p)
  mismatch+=int((~ok).sum());keep.extend(test[ok].tolist())
 out=np.array(keep,dtype=np.int64).reshape((-1,3))
 print('p,b',p,b,'input',len(cand),'bad',bad,'mismatch',mismatch,'survivors',len(out),flush=True)
 return out
for p,b,tgt in tests:
 if len(cand)==0:break
 cand=run(cand,p,b,tgt)
surv=[{'lambda':int(la),'lines':[Ls[i],Ls[j]]}for la,i,j in cand]
print('survivors',surv[:30],flush=True)
(here/'sieve_survivors.json').write_text(json.dumps(surv,indent=2)+'\n')
