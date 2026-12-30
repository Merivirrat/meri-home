from pathlib import Path
from collections import Counter,defaultdict
import ast,math,re
base=Path('../v220-bianchi-paramodular-occurrence-bridge')
pos={(int(d),lab) for d,lab,*_ in [l.split('\t') for l in (Path('../v222-genus2-Weil-descent')/'genus2.tsv').read_text().splitlines()[1:]]}
neg={}
for l in (Path('../v223-Jacobian-isogeny-class-decision')/'bfs2.log').read_text().splitlines():
 m=re.match(r'^\[(\d+), "([^"]+)", (\d+), \[\]\]$',l)
 if m:d,lab,n=m.groups();neg[int(d),lab]=int(n)
P={D:ast.literal_eval((base/f'd{D}-primes.txt').read_text()) for D in (31,59)}
R={D:{r.split()[1]+'-'+r.split()[2]:ast.literal_eval(r.split()[-1]) for r in (base/f'd{D}.txt').read_text().splitlines()} for D in (31,59)}
def factors(n):
 out=set();k=2
 while k*k<=n:
  if n%k==0:
   out.add(k)
   while n%k==0:n//=k
  k+=1
 if n>1:out.add(n)
 return out
counts=Counter()
print('D\tlabel\tminimum_genus\ttrace_possible_primes\t2_graph_size')
for l in (base/'lifts.tsv').read_text().splitlines()[1:]:
 d,lab,conj,N,L=l.split('\t');D,N=int(d),int(N);key=(D,lab)
 if key in pos:
  counts['2']+=1;print(D,lab,'2','-','-',sep='\t');continue
 pmap=defaultdict(list)
 for i,(q,h,p,f) in enumerate(P[D]):
  if f==1 and p!=D and N%p:pmap[p].append(i)
 ds={p:R[D][lab][ii[0]]-R[D][conj][ii[0]] for p,ii in pmap.items() if len(ii)==2}
 ds={p:v for p,v in ds.items() if v}
 assert len(ds)>1
 g=math.gcd(*ds.values());C=factors(g)|set(ds)
 poss=sorted(l for l in C if math.gcd(*(v for p,v in ds.items() if p!=l))%l==0)
 if neg[key]>1:gs='3'
 elif not poss:gs='4'
 else:gs='3_or_4'
 counts[gs]+=1;print(D,lab,gs,','.join(map(str,poss)),neg[key],sep='\t')
assert counts==Counter({'2':51,'3':57,'4':55,'3_or_4':3}),counts
print('PASS',dict(counts))
