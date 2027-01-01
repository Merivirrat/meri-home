import hashlib,json
from pathlib import Path
p=Path('/tmp/bianchi-source-pinned-v445/newforms/newforms.915.1-100')
b=p.read_bytes()
assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='2c5e6856f79177777ec6e953d1a1f7c7212f7535'
T=[]
for l in b.decode().splitlines():
 w=l.split()
 if w[:2]==['2.0.915.1','81.1'] and w[2] in ['b','c','d','e']:
  assert w[4:7]==['2','-1','0'] and w[-2]=='x'
  T.append([w[2],json.loads(w[-1])])
assert [x[0] for x in T]==['b','c','d','e'] and all(len(x[1])==26 for x in T)
Path('/tmp/v445-D915-source.gp').write_text('TARGET='+json.dumps(T,separators=(',',':'))+';\n')
print('PASS pinned source 4 exact rational nonCM target rows, 26 traces each')
