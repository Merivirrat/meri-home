from pathlib import Path
import re,collections
expected=set()
for l in Path('../v222-genus2-Weil-descent/neighbors.log').read_text().splitlines():
 if l.startswith('model '):
  _,d,lab,_=l.split(' ',3);expected.add((int(d),lab))
hist=collections.Counter();good=set();bad=set()
for l in Path('bfs2.log').read_text().splitlines():
 m=re.match(r'^\[(\d+), "([^"]+)", (\d+), (.*)\]$',l)
 if not m:continue
 d,lab,n,tail=m.groups();k=int(d),lab
 hist[int(n)]+=1
 (bad if tail=='[]' else good).add(k)
assert len(good)==15 and len(bad)==115 and sum(hist.values())==130
assert good==expected
print('class size histogram',dict(sorted(hist.items())))
print('additional positive',sorted(good))
print('excluded at 2',len(bad))
print('PASS')
