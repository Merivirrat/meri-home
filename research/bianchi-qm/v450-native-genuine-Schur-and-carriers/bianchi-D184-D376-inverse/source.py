from pathlib import Path
import hashlib,json
root=Path('/tmp/bianchi-source-pinned-v445')
manifest=dict((r.split()[1],r.split()[0]) for r in Path('bianchi-source-all-catalogue/manifest.tsv').read_text().splitlines())
R=[]
for D,sl in [(184,46),(376,94)]:
 rel=f'newforms/newforms.{sl}.1-100';b=(root/rel).read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==manifest[rel]
 for l in b.decode().splitlines():
  w=l.split()
  if w[1] in ('9.1','81.1') and w[2] in ('a','b'):
   assert w[3] in ('(3)','(9)') and w[5]=='-1' and w[6]=='0'
   R.append([D,w[1]+'-'+w[2],int(w[1].split('.')[0]),json.loads(w[-1])])
assert len(R)==8
Path('bianchi-D184-D376-inverse/source.gp').write_text('ROWS='+json.dumps(R,separators=(',',':'))+';\n')
