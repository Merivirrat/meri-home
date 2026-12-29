"""Fast numerical theta null evaluation and six-line inverse.
Heuristic numerical reconnaissance, NOT an algebraic certificate.
"""
import numpy as np, math,itertools,json,pathlib,cmath
here=pathlib.Path(__file__).resolve().parent
data=json.loads((here/'quotient_periods.json').read_text())
labels={'123':'1111','124':'0011','125':'0010','134':'0001','135':'0000','145':'1100','234':'1001','235':'1000','245':'0100','345':'0110'}
def points(Y,a,Rmax):
 R=np.linalg.cholesky(Y).T;out=[];v=np.zeros(4)
 def rec(i,left):
  if i<0:out.append(v.copy());return
  z=R[i,i+1:]@v[i+1:];s=math.sqrt(max(left,0))
  lo=math.ceil((-s-z)/R[i,i]-a[i]-1e-10);hi=math.floor((s-z)/R[i,i]-a[i]+1e-10)
  for k in range(lo,hi+1):
   v[i]=k+a[i];r=R[i,i]*v[i]+z
   rem=left-r*r
   if rem>=-1e-10:rec(i-1,rem)
 rec(3,Rmax)
 return np.array(out)
def theta(Z,Rmax=35):
 X=Z.real;Y=Z.imag;A={}
 P={}
 for lab,bits in labels.items():
  aa=np.array([int(x)for x in bits[:2]],float)/2;bb=np.array([int(x)for x in bits[2:]],float)/2
  a=np.r_[aa,-aa];b=np.r_[bb,-bb];key=tuple(a)
  if key not in A:
   pts=points(Y,a,Rmax)
   ex=np.exp(np.pi*(1j*np.einsum('ij,jk,ik->i',pts,X,pts)-np.einsum('ij,jk,ik->i',pts,Y,pts)))
   A[key]=(pts,ex)
  pts,ex=A[key]
  v=np.sum(ex*np.exp(2j*np.pi*(pts@b)))
  P[lab]=v*v
 return P, [len(pts)for pts,_ in A.values()]
def inv(P):
 if abs(P['124'])<1e-10*max(abs(z)for z in P.values()):return []
 r=P['145']/P['124'];w=P['235']/P['124'];e=P['234']/P['124'];b=P['135']/P['124'];D=w-r
 if abs(D)>1e-10:
  pol=[r*w*(1+D),2*e*r+(1+w)*D*e-D*r-b*D*D,e*(e-D)]
  if abs(pol[0])<1e-10:return []
  aa=np.roots(pol)
  return [(u,u+a*r,u+a,u+a*(1+w)) for a in aa for u in [(e+a*r)/D]]
 else:
  a=-e/r;uu=np.roots([1,a*(1+w)-1,-a*b]);return [(u,u+a*r,u+a,u+a*(1+w))for u in uu]
def brackets(v):
 u,v,s,t=v
 L=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,1],[1,u,v],[1,s,t]],complex)
 Q={}
 for lab in labels:
  rows=[int(x)-1 for x in lab];other=[i for i in range(6)if i not in rows]
  Q[lab]=np.linalg.det(L[rows])*np.linalg.det(L[other])
 return Q,L
def signed(L):
 # Find all permutations whose two tangent relations and signed branch hold.
 # Cramer's coordinates of L4,L5,L6 relative to first3. Check normalized products.
 hits=[]
 for pm in itertools.permutations(range(6)):
  M=L[list(pm)]
  if abs(np.linalg.det(M[:3]))<1e-10:continue
  v=M[3:]@np.linalg.inv(M[:3]);d,e,f=v[1]/v[0];a,b,c=v[2]/v[0]
  P=b*f;Q=c*d;R=a*e;T=b*d+a*f+c*e
  e1=(T-P)**2-4*Q*R;e2=(T-R)**2-4*P*Q;e3=2*T-P-R-4*Q
  norm=max(1,abs(P),abs(Q),abs(R),abs(T))
  err=max(abs(e1)/norm**2,abs(e2)/norm**2,abs(e3)/norm)
  if err<1e-7:hits.append((pm,err))
 return hits
out=[]
for item in data:
 if float(item['min_eig'])<.01:continue
 Z=np.array([[complex(float(a),float(b))for a,b in row] for row in item['Z']])
 T,n=theta(Z)
 print('case',item['k'],item['eps'],'theta points',n,'minbr',min(abs(z)for z in T.values())/max(abs(z)for z in T.values()),flush=True)
 for ix,v in enumerate(inv(T)):
  Q,L=brackets(v);piv=max(T,key=lambda k:abs(T[k]));err=max(abs(T[k]/T[piv]-Q[k]/Q[piv])for k in T)
  hits=signed(L) if err<1e-7 else []
  print(' branch',ix,'err',err,'signed permutations',len(hits),'v',v,flush=True)
  out.append({'k':item['k'],'eps':item['eps'],'ix':ix,'values':[[z.real,z.imag]for z in v],'err':err,'signed':[(list(pm),er)for pm,er in hits]})
  (here/'theta_float.json').write_text(json.dumps(out,indent=2)+'\n')
(here/'theta_float.json').write_text(json.dumps(out,indent=2)+'\n')
