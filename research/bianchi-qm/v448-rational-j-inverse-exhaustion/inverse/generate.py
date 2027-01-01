import ast, re, json,hashlib
from pathlib import Path
groups=[]
for line in Path('bianchi-fake-rational-dim/inverse/jsearch.log').read_text().splitlines():
 if not line.startswith('group '):continue
 m=re.match(r'group (\d+) labels (\[.*?\]) candidates (\d+) (.*)',line);assert m
 labels=ast.literal_eval(m[2]);js=ast.literal_eval(m[4])[:3]
 groups.append((int(m[1]),labels,js))
wanted={lab for i,labs,js in groups for lab in labs}
data={}
for row in Path('bianchi-source-all-catalogue/manifest.tsv').read_text().splitlines():
 sha,rel=row.split();b=(Path('/tmp/bianchi-source-pinned-v445')/rel).read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 for l in b.decode().splitlines():
  w=l.split();lab='-'.join(w[:3])
  if lab not in wanted:continue
  G=[re.sub(r'([0-9])a',r'\1*a',g.replace('i','a').replace('w','a').replace('t','a')) for g in w[3][1:-1].split(',')]
  data[lab]=f'["{lab}",{int(w[1].split(".")[0])},[{",".join(G)}],{w[-1]}]'
assert set(data)==wanted
def fmt(g):
 i,ls,js=g;D=int(ls[0].split('.')[2]);assert all(int(l.split('.')[2])==D for l in ls)
 return f'[{i},{D},[{",".join(f"{a}/{b}" for a,b in js)}],[{",".join(data[l] for l in ls)}]]'
Path('/tmp/v448-fake-input.gp').write_text('GROUPS=['+','.join(fmt(x) for x in groups)+'];\n')
