from pathlib import Path
from ast import literal_eval
m={}
for f in ('glue.log','neighbors.log'):
 for l in Path(f).read_text().splitlines():
  if l.startswith('model '):
   _,d,lab,rest=l.split(' ',3);p,q=rest.split('] [');key=int(d),lab
   assert key not in m
   m[key]=[literal_eval(p+']'),literal_eval('['+q) or [0]]
for l in Path('genus2.tsv').read_text().splitlines()[1:]:
 d,lab,p,q=l.split('\t')
 assert m[int(d),lab]==[list(map(int,p.split(','))),list(map(int,q.split(',')))],(d,lab)
print('PASS exact same',len(m),'compact models')
