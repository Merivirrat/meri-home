from km import *
assert R==p*p and p==13
# line y=(1−x)/2, quadratic x²+5x+3i+1
half=pow(2,-1,R)
def timesx(v):return np.array([-(3*I+1)*int(v[1]),int(v[0])-5*int(v[1])],dtype='int64')%R
def polyval(e):
 u=np.array([1,0],dtype='int64')
 for _ in range(e[0]):u=timesx(u)
 for _ in range(e[1]):u=(half*(u-timesx(u)))%R
 return u
ER=np.column_stack([polyval(e) for e in V[2]])
W=kernel(np.vstack([jetmatrix(V[2],P,6),ER]));assert W.shape[1]==6
D=sub(W,WP)
N={5:2198,8:2744}[ip];A,B,C=[times(t,N) for t in (G0,G1,D)]
assert all(zero(times(t,p)) for t in (A,B,C))
U=[W0];V=[W0]
for i in range(1,p):U.append(add(U[-1],A));V.append(add(V[-1],B))
Cn=neg(C);matches=[]
for i in range(p):
 for j in range(p):
  if zero(add(add(U[i],V[j]),Cn)):matches.append((i,j))
print('independent second degree2 class test',ip,'matches to known span mod13',matches)
if not matches:print('PASS rank>=3 from actual independent genus3 Jacobian divisor')
