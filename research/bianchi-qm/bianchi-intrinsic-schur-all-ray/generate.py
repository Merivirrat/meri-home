import hashlib,json,re
from pathlib import Path
R=[json.loads(l) for l in Path('bianchi-source-all-catalogue/sieve.log').read_text().splitlines() if l.strip().startswith('[')]
want={r[0]:r[4] for r in R if r[4] is not None and r[4]}
assert len(want)==212
def coeffs(s):
    s=s.replace('i','a').replace('t','a').replace('w','a')
    assert re.fullmatch(r'[-+0-9a]+',s)
    u=v=0
    for z in re.findall(r'[-+]?[0-9]*a|[-+]?[0-9]+',s):
        if z.endswith('a'):
            t=z[:-1];v+=int(t) if t not in ('','+','-') else (-1 if t=='-' else 1)
        else:u+=int(z)
    assert u or v
    return [u,v]
root=Path('/tmp/bianchi-source-pinned-v445')
rows=[]
for line in Path('bianchi-source-all-catalogue/manifest.tsv').read_text().splitlines():
 sha,rel=line.split()
 b=(root/rel).read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 for l in b.decode().splitlines():
  w=l.split();lab='-'.join(w[:3])
  if lab not in want:continue
  assert w[6]=='0' and w[-2]=='x' and w[4]=='2'
  rows.append([lab,int(w[0].split('.')[2]),int(w[1].split('.')[0]),[coeffs(z) for z in w[3][1:-1].split(',')],json.loads(w[-1]),want[lab]])
assert len(rows)==len(want) and {r[0] for r in rows}==set(want)
rows.sort(key=lambda r:(r[1],r[2],r[0]))
Path('bianchi-intrinsic-schur-all-ray/input.gp').write_text('ROWS='+json.dumps(rows,separators=(',',':'))+';\n')
