from pathlib import Path
import hashlib,json
root=Path('/tmp/bianchi-source-pinned-v445')
rel='newforms/newforms.915.1-100'
manifest={rel:'2c5e6856f79177777ec6e953d1a1f7c7212f7535'}
b=(root/rel).read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==manifest[rel]
T={}
for l in b.decode().splitlines():
 w=l.split()
 if w[0]=='2.0.915.1' and w[1]=='81.1' and w[2] in 'bcde':
  assert w[3]=='(9)' and w[4]=='2' and w[6]=='0' and w[-2]=='x'
  T[w[2]]=json.loads(w[-1])
assert len(T)==4 and all(len(v)==26 for v in T.values())
assert all([a%2 for a in v]==[a%2 for a in T['b']] for v in T.values())
Path('bianchi-D915-residual/target.gp').write_text('T='+json.dumps(T['b'],separators=(',',':'))+';\n')
print(manifest[rel],len(T),len(T['b']),[a%2 for a in T['b']])
