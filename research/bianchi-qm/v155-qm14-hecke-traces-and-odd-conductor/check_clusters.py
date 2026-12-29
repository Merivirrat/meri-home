import ast,re,collections
from fractions import Fraction as F
from pathlib import Path
z=Path(__file__).with_name('cluster.log').read_text()
out={}
for ln in z.splitlines():
 if ln.startswith('D='):D=int(ln.split()[0][2:])
 m=re.match(r'p=(\d+) pr(\d+) K/M e=(\d+) residue deg abs=\d+ w residue=(.*?) c val=([^ ]+) V=\[(.*)\]',ln)
 if not m:continue
 p,n,e,w,c,M=m.groups();p=int(p);e=int(e);c=F(c)
 M=[[F(v.strip()) for v in row.split(',')] for row in M.split(';')]
 assert len(M)==6 and all(len(row)==6 for row in M)
 clusters={}
 for i in range(6):
  for d in {M[i][j] for j in range(6) if i!=j}:
   ix=tuple(j for j in range(6) if M[i][j]>=d)
   dep=min(M[a][b] for a in ix for b in ix if a!=b)
   clusters[ix]=dep
 assert tuple(range(6)) in clusters
 R=tuple(range(6))
 proper=[s for s in clusters if s!=R]
 assert all(len(s)%2==1 for s in proper)
 # There are no size 5 or >=4 proper clusters here. R principal except if exactly two odd triple children.
 assert e>1 or all(len(s)==3 for s in proper),proper
 principal=proper[:] if e==1 else []
 if e==1 and len(proper)!=2:principal.append(R)
 nus=sorted([c+sum(min(clusters[s],M[s[0]][j]) for j in range(6)) for s in principal])
 # Good-Jac criterion for odd residue characteristic; ramification automatically prevents good.
 good=e==1 and all(v.denominator==1 and v.numerator%2==0 for v in nus)
 assert e in [1,2] and e%p!=0  # tame root field; tame potentially good over ramified quadratic further
 key=(D,p,w if w.isdigit() else 'inert')
 sig=(e,c,tuple(sorted(clusters.values())),tuple(nus),good)
 if key in out:assert out[key]==sig,(key,out[key],sig)
 else:out[key]=sig
for (D,p,w),(e,c,dep,nu,good) in sorted(out.items()):
 print(D,p,w,'root e',e,'lc valuation',c,'depths',dep,'principal nu',nu,'rank2 conductor',0 if good else 2)
