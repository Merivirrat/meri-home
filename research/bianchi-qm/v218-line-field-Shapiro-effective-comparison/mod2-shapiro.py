from pathlib import Path
import ast,collections
R=[ast.literal_eval(l) for l in Path('livne-line.log').read_text().splitlines() if l.startswith('[')]
groups=collections.defaultdict(list)
for r in R:groups[r[0]].append(r)
def rank(vectors):
 B={};selected=[]
 for row,bits in vectors:
  x=sum(b<<i for i,b in enumerate(bits))
  while x:
   k=x.bit_length()-1
   if k in B:x^=B[k]
   else:B[k]=x;selected.append(row);break
 return len(B),selected
vectors=[];counts=collections.Counter();K=[]
# K sign field K(sqrt2); all source primes of order3 are split in sign.
# K bits [2,-1] by q=norm of K prime; derive q from p and degree: valid p split or inert.
# When p split, use Legendre symbols; for inert q=p^2 both rational elements squares.
# The rows in livne-line.log alone store rational p; separately compute q from source prime labels.
P=ast.literal_eval(Path('prime-labels.txt').read_text().splitlines()[0].split('right ')[1])
for i,G in sorted(groups.items()):
 f=sorted(r[3] for r in G);o={ (1,1,1):1,(1,2):2,(3,):3}[tuple(f)];counts[o]+=1
 if o>1:vectors.extend((r,r[-1]) for r in G)
 if o==3:
  q=P[i-1][0];p=G[0][1]
  bits=[int(pow(a%p,(p-1)//2,p)!=1) if q==p else 0 for a in (2,-1)]
  K.append(([i,q,p],bits))
print('counts',dict(counts))
print('cubic line rank',rank(vectors))
print('K order3 rank',rank(K))
assert rank(vectors)[0]==5 and rank(K)[0]==1 and all(b[0]==0 for _,b in K)
