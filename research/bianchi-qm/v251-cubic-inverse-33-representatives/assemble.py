"""Build the local candidate list from bounded projective search and pinned input."""
import ast,json,re,sys
from pathlib import Path
D=json.loads(Path("field-data.json").read_text())
wanted={z['label'] for z in D}
rows={}
for s in Path(sys.argv[1]).read_text().splitlines():
 if not s.startswith('2.0.31.1 '):continue
 l=s.split()[1]+'-'+s.split()[2]
 if l in wanted:rows[l]=ast.literal_eval(s.rsplit(' x ',1)[1])
out=[]
for rec in D:
 l=rec['label']; choices=[]
 for p in [Path('res-'+l+'.txt'),Path('big-res-'+l+'.txt'),Path('huge-res-'+l+'.txt')]:
  if p.exists():choices=[list(map(int,m.split())) for m in re.findall(r'^SURVIVOR ([-0-9 ]+)$',p.read_text(),re.M)]
  if choices:break
 if not choices:raise ValueError(l)
 assert len(rows[l])==100
 out.append([l,rec['coeff'],choices,rows[l]])
assert len(out)==33 and sum(len(x[2]) for x in out)==36
Path('candidates.gp').write_text("DC="+json.dumps(out)+";\nPALL="+Path('prime-order.txt').read_text().strip()+";\n")
