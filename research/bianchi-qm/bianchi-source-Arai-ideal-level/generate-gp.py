# Read pinned source without publishing raw records.
import re,hashlib
from pathlib import Path
import ast
s=Path('bianchi-source-Arai-ideal-level/scan.py').read_text()
SRC=ast.literal_eval(s[s.index('SRC=')+4:s.index('\ndef coeffs')])
ns={}
exec(s[s.index('def coeffs'):s.index('\ndef local_factor')],{'re':re},ns)
cf=ns['coeffs']
with open('/tmp/v439-level-input.gp','w') as o:
 for D,(slug,end,sha) in SRC.items():
    b=(Path('bianchi-source-Arai/private')/f'newforms.{slug}.1-{end}').read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    rows=[]
    for line in b.decode().splitlines():
        w=line.split()
        if w[-2]!='x' or w[5]!='0' or w[6]!='0':continue
        assert w[4]=='2'
        N=int(w[1].split('.')[0]);G=[list(cf(z)) for z in w[3][1:-1].split(',')]
        rows.append([N,G])
    print(f'S{abs(D)}={str(rows)};',file=o)
