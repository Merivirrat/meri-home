from pathlib import Path
import ast,json,collections
out=[];euler=[]
for D in (31,59):
 rows={l.split()[1]+'-'+l.split()[2]:json.loads(l.split()[-1]) for l in Path(f'd{D}.txt').read_text().splitlines()}
 P=ast.literal_eval(Path(f'd{D}-primes.txt').read_text())
 groups=collections.defaultdict(list)
 for i,(q,b,p,f) in enumerate(P):groups[p].append(i)
 ix={}
 for p,ii in groups.items():
  if len(ii)==2:
   assert P[ii[0]][3]==P[ii[1]][3]==1
   ix[ii[0]],ix[ii[1]]=ii[1],ii[0]
  elif P[ii[0]][3]==2 or p==D:ix[ii[0]]=ii[0]
 # skip incomplete final split pair if any 
 done=set()
 for lab,T in sorted(rows.items()):
  if lab in done:continue
  n=int(lab.split('.')[0]);cand=[other for other,U in rows.items() if int(other.split('.')[0])==n and all(U[i]==T[j] for i,j in ix.items())]
  assert len(cand)==1 and cand[0]!=lab,(D,lab,cand)
  partner=cand[0];done.update((lab,partner));
  out.append([D,lab,partner,n,D*D*n])
  good=0
  for p,ii in groups.items():
   if n%p==0 or p==D:continue
   if len(ii)==2:
    a,b=(T[i] for i in ii);poly=[1,-a-b,a*b+2*p,-p*(a+b),p*p];kind='split'
   elif P[ii[0]][3]==2:
    a=T[ii[0]];poly=[1,0,-a,0,p*p];kind='inert'
   else:continue
   euler.append([D,lab,p,kind,poly]);good+=1
  assert good>0
 assert len(done)==len(rows)
 print('D',D,'labels',len(rows),'pairs',len(rows)//2,'matched trace indices',len(ix))
assert len(out)==166
with open('lifts.tsv','w') as f:
 f.write('D_K_abs\tBianchi_1\tBianchi_2\tconductor_over_K_norm\tparamodular_level\n')
 for x in out:f.write('\t'.join(map(str,x))+'\n')
with open('spin-euler.tsv','w') as f:
 f.write('D_K_abs\tBianchi_1\tp\tsplitting\tcoefficients ascending in T\n')
 for x in euler:f.write('\t'.join(map(str,x))+'\n')
print('pairs total',len(out),'good spin Euler polynomials',len(euler))
