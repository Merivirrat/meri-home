from pathlib import Path
import ast,collections
root=Path('../v220-bianchi-paramodular-occurrence-bridge')
def sf(n):
 s=-1 if n<0 else 1;n=abs(n);p=2
 while p*p<=n:
  a=0
  while n%p==0:n//=p;a^=1
  if a:s*=p
  p+=1
 return s*n
for D in (31,59):
 P=ast.literal_eval((root/f'd{D}-primes.txt').read_text())
 R={r.split()[1]+'-'+r.split()[2]:ast.literal_eval(r.split()[-1]) for r in (root/f'd{D}.txt').read_text().splitlines()}
 for l in (root/'lifts.tsv').read_text().splitlines()[1:]:
  d,a,b,N,_=l.split('\t')
  if int(d)!=D:continue
  N=int(N);rows=collections.defaultdict(list)
  for i,(q,h,p,f) in enumerate(P):
   if f==1 and p!=D and N%p:rows[p].append(i)
  for p,ii in rows.items():
   if len(ii)!=2:continue
   t,u=R[a][ii[0]],R[b][ii[0]]
   if bool(t%p)!=bool(u%p):
    print(D,a,p,t,u,'ordinary vs supersingular');break
   if t%p and u%p and sf(t*t-4*p)!=sf(u*u-4*p):
    print(D,a,p,t,u,'different ordinary fields',sf(t*t-4*p),sf(u*u-4*p));break
  else:raise Exception((D,a,'no witness'))
