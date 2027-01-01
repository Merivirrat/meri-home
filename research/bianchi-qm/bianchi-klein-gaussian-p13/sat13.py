from km import *
assert R==p*p and p==13
N={5:2198,8:2744}[ip]
A,B=times(G0,N),times(G1,N)
assert zero(times(A,p)) and zero(times(B,p))
U=[W0];V=[W0]
for i in range(1,p):U.append(add(U[-1],A));V.append(add(V[-1],B))
for i in range(p):
 for j in range(p):
  assert zero(add(U[i],V[j]))==(i==j==0),(i,j)
print('PASS 13-saturation at i=',ip,' via 169 exact formal group comparisons')
