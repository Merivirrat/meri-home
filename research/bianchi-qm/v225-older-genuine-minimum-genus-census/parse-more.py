from pathlib import Path
import re
from fractions import Fraction
from collections import Counter
c=Counter()
with open('fiber-models.tsv','w') as o:
 o.write('D\tlabel\tgenus\tR_descending\tS_descending\tcomplement_descending\n')
 for l in Path('fiber-more.log').read_text().splitlines():
  m=re.match(r'^\[(\d+), "([^"]+)", (\d+), (.*), (\d+), \[([^\]]*)\], \[([^\]]*)\], \[([^\]]*)\]\]$',l)
  if not m:continue
  d,lab,g,root,shift,R,S,C=m.groups()
  c[int(g)]+=1
  o.write('\t'.join((d,lab,g,*[','.join(str(Fraction(v.strip())) for v in arr.split(',')) for arr in (R,S,C)]))+'\n')
assert c==Counter({4:12}),c
print(c)
