"""Enumerate Fp-lines tangent twice to an exact canonical quartic, compare auxiliary 6-letter fiber."""
import sys, re, ast,math
p=int(sys.argv[1]); eps=int(sys.argv[2]) if len(sys.argv)>2 else 0
logs=open(sys.argv[3] if len(sys.argv)>3 else 'bianchi-genus-one-qm14/graph-canonical-'+('plus' if eps==0 else 'minus')+'.log').read()
row=next(l for l in logs.splitlines() if l.startswith('canonical quartic'))
vs=ast.literal_eval(row.split(' coeff ')[1].split('~')[0]);ex=[(i,j,4-i-j) for i in range(5) for j in range(5-i)]
terms=list(zip(ex,vs))
def isbsq(v): # binary quartic on projective line, scalar square allowed
 k=next((i for i,a in enumerate(v) if a%p),None)
 if k is None:return False
 if k%2:return False
 v=v[k:]; c=v[0]%p; d=pow(2*c,-1,p); u=[1]
 for j in range(1,(4-k)//2+1):
  u.append((v[j]-c*sum(u[i]*u[j-i] for i in range(1,j)))*d%p)
 return all((v[j]-c*sum(u[i]*u[j-i] for i in range(len(u)) if 0<=j-i<len(u)))%p==0 for j in range(len(v)))
def check(i0,a,b):
 ind=[i for i in range(3) if i!=i0]; c=[0]*5
 for ex,v in terms:
  k=ex[i0]
  for l in range(k+1):c[ex[ind[0]]+l]+=v*math.comb(k,l)*pow(a,l,p)*pow(b,k-l,p)
 return isbsq(c)
hits=[]
for a in range(p):
 for b in range(p):
  if check(2,a,b):hits.append([a,b,-1])
for a in range(p):
 # y=a x => ind=(x,z), so b=0; plus plane x=0.
 if check(1,a,0):hits.append([a,-1,0])
if check(0,0,0):hits.append([-1,0,0])
print("bitangent Fp",p,eps,len(hits),hits)
