"""Recover quadratic norm form from its precisely spanning evaluation rows."""
import json,pathlib
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'norm_test_rows.json').read_text());rows=D['rows']
pairs=[(i,j)for i in range(6)for j in range(i,6)]
A=[[(r['row'][i]*r['row'][j])%3 for i,j in pairs]+[r['norm']]for r in rows]
n=len(pairs)
for i in range(n):
 j=next(j for j in range(i,len(A))if A[j][i]);A[i],A[j]=A[j],A[i]
 v=pow(A[i][i],-1,3);A[i]=[x*v%3 for x in A[i]]
 for j in range(len(A)):
  if j!=i and A[j][i]:
   z=A[j][i];A[j]=[(x-z*y)%3 for x,y in zip(A[j],A[i])]
assert all(not any(r)for r in A[n:])
M=[[0]*6 for _ in range(6)]
for s,(i,j)in enumerate(pairs):M[i][j]=M[j][i]=A[s][-1]*(1 if i==j else 2)%3
print('symmetric norm matrix',M)
assert M==[[2,1,2,0,0,0],[1,1,1,1,0,0],[2,1,2,0,0,0],[0,1,0,2,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]
B=[v[:]for v in M];k=0
for i in range(6):
 inds=[j for j in range(k,6)if B[j][i]]
 if not inds:continue
 j=inds[0];B[k],B[j]=B[j],B[k];z=pow(B[k][i],-1,3);B[k]=[x*z%3 for x in B[k]]
 for j in range(6):
  if j==k:continue
  z=B[j][i];B[j]=[(x-z*y)%3 for x,y in zip(B[j],B[k])]
 k+=1
print('rank',k,'kernel linear equations',B[:k])
assert k==2
