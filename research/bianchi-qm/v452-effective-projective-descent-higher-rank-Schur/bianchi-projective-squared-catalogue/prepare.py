from pathlib import Path
import json
root=Path('/tmp/bianchi-source-pinned-v445')
M={}
for line in Path('bianchi-source-all-catalogue/manifest.tsv').read_text().splitlines():
 _,rel=line.split()
 for l in (root/rel).open():
  w=l.split();D=int(w[0].split('.')[2]);M[D]=max(M.get(D,0),w[-1].count(',')+1)
Path('/tmp/v452-squared-max.gp').write_text('DATA='+json.dumps(sorted(M.items()),separators=(',',':'))+';\n')
print(len(M),max(M.values()))
