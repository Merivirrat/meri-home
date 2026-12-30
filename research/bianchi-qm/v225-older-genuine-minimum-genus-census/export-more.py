import ast,re
from pathlib import Path
from fractions import Fraction
pos={}
neg=set()
for l in Path('glue-more.log').read_text().splitlines():
 if l.startswith('model '):
  _,d,lab,rest=l.split(' ',3);p,q=rest.split('] [')
  pos[int(d),lab]=[literal for literal in (ast.literal_eval(p+']'),ast.literal_eval('['+q) or [0])]
 elif l.startswith('['):
  d,lab,n,h=ast.literal_eval(l)
  if not h:neg.add((d,lab))
assert len(pos)==14 and len(neg)==12
with open('genus2.tsv','w') as o:
 o.write('D\tlabel\tP_descending\tQ_descending\n')
 for (d,lab),(p,q) in sorted(pos.items()):o.write(f'{d}\t{lab}\t'+','.join(map(str,p))+'\t'+','.join(map(str,q))+'\n')
s=Path('../v224-minimum-curve-genus-hierarchy/fiber.gp').read_text().splitlines()
base='\n'.join(l for l in s if not l.startswith('K=bnfinit') and l!='print("PASS");')+'\n'
base+='read("reps.gp");\n'
for D,lab in sorted(neg):base+=f'for(i=1,#REPS,if(REPS[i][1]=={D}&&REPS[i][2]=="{lab}",K=bnfinit(y^2-y+{(D+1)//4});output({D},"{lab}",REPS[i][3],K,0)));\n'
Path('fiber-more.gp').write_text(base+'print("PASS");\n')
