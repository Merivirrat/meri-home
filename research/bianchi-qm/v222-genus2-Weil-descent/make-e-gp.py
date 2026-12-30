from pathlib import Path
from ast import literal_eval
mods={}
for l in Path('../v220-bianchi-paramodular-occurrence-bridge/models-all.tsv').read_text().splitlines()[1:]:
 d,lab,c=l.split('\t');mods[int(d),lab]=c
with open('euler.gp','w') as o:
 o.write('default(parisizemax,2000000000);\n')
 for l in Path('genus2.tsv').read_text().splitlines()[1:]:
  d,lab,pp,qq=l.split('\t');d=int(d)
  o.write(f'K=bnfinit(y^2-y+{(d+1)//4});a=Mod(y,K.pol);E=ellinit([{mods[d,lab]}],K); J=ellglobalred(E)[1];\n')
  o.write(f'forprime(p=3,199,if({d}%p==0||matdet(J)%p==0,next);V=idealprimedec(K,p);ap=vector(#V,i,ellap(E,V[i]));if(#ap==2,c=[1,-ap[1]-ap[2],ap[1]*ap[2]+2*p,-p*(ap[1]+ap[2]),p^2];print([{d},"{lab}",p,"split",c]),c=[1,0,-ap[1],0,p^2];print([{d},"{lab}",p,"inert",c])));\n')
