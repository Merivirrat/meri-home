import hashlib,json
from pathlib import Path
p=Path('/tmp/bianchi-source-pinned-v445/newforms/newforms.903.1-100')
b=p.read_bytes()
m=dict((x.split()[1],x.split()[0]) for x in Path('bianchi-source-all-catalogue/manifest.tsv').read_text().splitlines())
sha=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert sha==m['newforms/newforms.903.1-100']
T=[]
for l in b.decode().splitlines():
 w=l.split()
 if w[:2]==['2.0.903.1','81.1'] and w[2] in 'abcdghij':
  assert w[4:7]==['2','-1','0'] and w[-2]=='x'
  T.append([w[2],json.loads(w[-1])])
assert len(T)==8 and all(len(x[1])==26 for x in T)
Path('/tmp/v447-D903-source.gp').write_text('TARGET='+json.dumps(T,separators=(',',':'))+';\n')
print(sha,'eight authentic rational nonCM rows')
