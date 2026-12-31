from pathlib import Path
import ast
p=Path('final.log');s=next(x for x in p.read_text().splitlines() if x.startswith('["derived defect equations"'));rows=ast.literal_eval(s)[1]
assert len(rows)==98
A=[v[4]+[v[3]] for v in rows];solution=[1,2,0,0,0];assert all(sum(a*b for a,b in zip(row[:5],solution))%3==row[5] for row in A)
M=[row[:] for row in A];r=0;pivs=[]
for col in range(5):
 j=next((j for j in range(r,len(M)) if M[j][col]%3),None)
 if j is None:continue
 pivs.append(j+1);M[r],M[j]=M[j],M[r];M[r]=[(x*pow(M[r][col],-1,3))%3 for x in M[r]]
 for j in range(len(M)):
  if j!=r:M[j]=[(a-M[j][col]*b)%3 for a,b in zip(M[j],M[r])]
 r+=1
assert r==5 and all(all(x==0 for x in row) for row in M[5:]) and [M[i][-1] for i in range(5)]==solution
print('PASS independent Gaussian elimination: 98 rows, rank 5, consistent, unique (1,2,0,0,0)')
