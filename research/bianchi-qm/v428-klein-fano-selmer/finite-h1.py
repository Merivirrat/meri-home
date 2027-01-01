import runpy
a=runpy.run_path('bianchi-klein-fano-selmer/group.py')
N=a['N'];V=a['V'];VV=a['VV'];act=a['act'];G=a['G'];idx=a['idx'];P8=a['P8']
def mul(g,h):return tuple(g[i] for i in h)
I=tuple(range(8))
def perm(a,b,c,d):return tuple(idx(a*u+b*v,c*u+d*v) for u,v in P8)
gens=[perm(1,1,0,1),perm(0,-1,1,0)]
def cocycles(N,VV,gens):
 n=0;representatives=[]
 from itertools import product
 for vals in product(sorted(VV),repeat=len(gens)):
  c={I:0};q=[I];ok=True
  while q and ok:
   g=q.pop()
   for h,z in zip(gens,vals):
    k=mul(g,h);w=c[g]^act(g,z)
    if k in c:
     if c[k]!=w:ok=False;break
    else:c[k]=w;q.append(k)
  if ok:
   assert set(c)==N;n+=1;representatives.append(vals)
 return n,representatives
for vv in (VV,a['UU']):
 n,rep=cocycles(N,vv,gens)
 cob={tuple(v^act(g,v) for g in gens) for v in vv}
 assert len(cob)==8 and set(cob)<=set(rep)
 print("Z1",n,"B1",len(cob),"H1",n//len(cob))
