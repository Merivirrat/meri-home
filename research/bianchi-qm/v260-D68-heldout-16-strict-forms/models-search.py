from pathlib import Path
from math import gcd
from itertools import product
import ast,subprocess
ROWS=ast.literal_eval(Path('rows68.gp').read_text().splitlines()[0][5:-1]);LABS=ast.literal_eval(Path('rows68.gp').read_text().splitlines()[1][5:-1])
F0={0:[(-1,0),(6,0),(2,-2)],1:[(-1,0),(-1,-2),(5,2)],2:[(0,-1),(-6,0),(-1,1)]}
Ps=[(2,1),(3,1),(3,2),(7,2),(7,5),(11,4),(11,7),(13,3),(13,10),(17,0),(23,11),(23,12),(5,None),(31,13),(31,18),(53,6),(53,47),(71,14),(71,57),(79,33),(79,46),(89,28),(89,61),(101,36),(101,65)]
def data(ix):
 lev=int(LABS[ix].split('.')[0]);src=ROWS[ix];fs=F0[{1002:0,1014:1,1023:2}[lev]];ans=[]
 for sg in [1,-1]:
  restraints=[]; bad=False
  for ind,(p,h) in enumerate(Ps):
   if p==2 or lev%p==0 or h is None:continue
   a=(-h)%p;b,c,d=[(u+sg*a*v)%p for u,v in fs]
   def f(x):return ((x+b)*x*x+c*x+d)%p
   D=(b*b*c*c-4*c**3-4*b**3*d-27*d*d+18*b*c*d)%p
   if not D:continue
   nroots=sum(f(x)==0 for x in range(p)); ht=src[ind]
   if (nroots==0)!=(ht%2==1):bad=True;break
   leg=[0]*p
   for x in range(1,p):leg[x*x%p]=1
   for x in range(1,p):
    if leg[x]==0:leg[x]=-1
   ts=[]
   for t in range(p):
    if f(-b-2*t)==0:continue
    c1,c2,c0=(3*t*t+2*b*t+c)%p,(3*t+b)%p,f(t)
    tr=-sum(leg[(x*(x+c1)**2-(c2*x+c0)**2)%p] for x in range(p))
    if tr*tr==ht*ht:ts.append(t)
   if sum(leg[f(x)] for x in range(p))**2==ht**2:ts.append(p)
   restraints.append((p,a,ht,ts))
  if not bad:ans.append((sg,restraints))
 assert len(ans)==1
 return ans[0]
for ix in [0,1,4,6]:
 sg,R=data(ix);fn=f'allow-{ix}.txt';Path(fn).write_text(''.join(f'{p} {a} {h} {len(ts)} '+' '.join(map(str,ts))+'\n' for p,a,h,ts in R));print(ix,LABS[ix],sg,len(R),flush=True)
 res=subprocess.run(['./blind',fn,'256','256'],capture_output=True,text=True,check=True)
 Path(f'bounded-{ix}.log').write_text(res.stdout);print(res.stdout[:250],flush=True)
