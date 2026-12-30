from pathlib import Path
import re,json
representatives={}
levels={l.split()[0]:l.split(' p5')[0].split(' ',1)[1].strip() for l in Path('levels.log').read_text().splitlines()}
for l in Path('twists.log').read_text().splitlines():
 if not l.startswith('MODEL '):continue
 m=re.match(r'MODEL (\S+) A Mod\((.*?), y\^2 - y \+ 8\) B Mod\((.*?), y\^2 - y \+ 8\) H (\[.*?\]) h ',l)
 assert m,l
 lab,A,B,H=m.groups();assert H==levels[lab.split('-')[0]]
 key=len(A)+len(B)
 if lab not in representatives or key<representatives[lab][0]:representatives[lab]=(key,A,B,H)
assert len(representatives)==94
with open('models.gp','w') as f:
 f.write('M=['+','.join('['+json.dumps(lab)+','+A+','+B+','+H+']' for lab,(k,A,B,H) in sorted(representatives.items()))+'];\n')
with open('models.tsv','w') as f:
 f.write('label\tA (y=a)\tB (y=a)\tconductor HNF\n')
 for lab,(k,A,B,H) in sorted(representatives.items()): f.write('\t'.join((lab,A,B,H))+'\n')
