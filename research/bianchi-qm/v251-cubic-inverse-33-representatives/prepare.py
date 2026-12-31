import ast, json, sys
from pathlib import Path
import numpy as np
rows={}
for s in Path(sys.argv[1]).read_text().splitlines():
 if not s.startswith('2.0.31.1 '): continue
 label=s.split()[1]+'-'+s.split()[2]
 rows[label]=ast.literal_eval(s.rsplit(' x ',1)[1])
P=ast.literal_eval(Path('prime-order.txt').read_text())
F=[(r['label'],r['coeff']) for r in json.loads(Path('field-data.json').read_text())]
DATA=[]
for label, coeff in F:
 traces=rows[label]; norm=int(label.split('.')[0]); A=[]
 for (q,b,p,e),tr in zip(P,traces):
  if e!=1 or p in [2,31] or norm%p==0: continue
  a=(-b)%p
  c0,c1,c2,c3=[(u+v*a)%p for u,v in coeff]
  assert c3==1
  disc=(c2*c2*c1*c1-4*c1**3-4*c2**3*c0-27*c0*c0+18*c2*c1*c0)%p
  if not disc:continue
  chi=np.array([0]+[1 if pow(x,(p-1)//2,p)==1 else -1 for x in range(1,p)],dtype=np.int64)
  xs=np.arange(p,dtype=np.int64)
  ts=xs[:,None]
  aa=(c2+3*ts)%p;bb=(c1+2*c2*ts+3*ts**2)%p;cc=(c0+c1*ts+c2*ts**2+ts**3)%p
  bb1=(aa**2-2*bb)%p;bb2=(bb**2-2*aa*cc)%p;bb3=cc**2%p
  val=(xs**3-bb1*xs**2+bb2*xs-bb3)%p
  aps=-np.sum(chi[val],axis=1)
  # disc(F_t)=disc(f) f(Tr(alpha)-2t)^2 where Tr(alpha)=-c2.
  zz=(-c2-2*xs)%p
  nonsingular=(zz**3+c2*zz**2+c1*zz+c0)%p!=0
  good=list(map(int,np.flatnonzero((aps**2==tr**2)&nonsingular)))
  ap0=-int(np.sum(chi[(xs**3+c2*xs**2+c1*xs+c0)%p]))
  if ap0**2==tr**2:good.append(p)
  if not good:raise RuntimeError((label,p,a,tr,"no compatible residue"))
  A.append((p,a,tr,good))
  if len(A)>=48:break
 Path('allowed-'+label+'.txt').write_text('\n'.join(f"{p} {a} {tr} {len(V)} "+" ".join(map(str,V)) for p,a,tr,V in A)+"\n")
 DATA.append({"label":label,"coeff":coeff,"nrows":len(A)})
 print(label,coeff,"rows",len(A))
assert len(DATA)==33
