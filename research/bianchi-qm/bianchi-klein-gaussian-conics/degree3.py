import sys
sys.path.insert(0,'bianchi-klein-gaussian-p13')
from km import *
assert R==p*p and p==13
# y=1−x−x²; x³−3x²−(5i+4)x−(2i+3)=0
def timesx(v):return np.array([(2*I+3)*int(v[2]),int(v[0])+(5*I+4)*int(v[2]),int(v[1])+3*int(v[2])],dtype='int64')%R
def polyval(e):
 u=np.array([1,0,0],dtype='int64')
 for _ in range(e[0]):u=timesx(u)
 for _ in range(e[1]):u=(u-timesx(u)-timesx(timesx(u)))%R
 return u
ER=np.column_stack([polyval(e) for e in V[2]])
W=kernel(np.vstack([jetmatrix(V[2],P,5),ER]));assert W.shape[1]==6
D=sub(W,WP)
N={5:2198,8:2744}[ip];A,B,C=[times(t,N) for t in (G0,G1,D)]
assert all(zero(times(t,p)) for t in (A,B,C))
U=[W0];V1=[W0]
for i in range(1,p):U.append(add(U[-1],A));V1.append(add(V1[-1],B))
Cn=neg(C);matches=[]
for i in range(p):
 for j in range(p):
  if zero(add(add(U[i],V1[j]),Cn)):matches.append((i,j))
print('independent new degree3 class test',ip,'matches to known span mod13',matches)
if not matches:print('PASS rank>=3 from actual independent genus3 Jacobian divisor')
