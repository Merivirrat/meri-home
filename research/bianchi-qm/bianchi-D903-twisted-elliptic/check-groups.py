import json,hashlib
from pathlib import Path
v={w[2]:json.loads(w[-1]) for l in Path('/tmp/bianchi-source-pinned-v445/newforms/newforms.903.1-100').read_text().splitlines() if (w:=l.split())[:2]==['2.0.903.1','81.1'] and w[2] in 'abcdghij'}
for group in ['abij','cdgh']:
 assert len({tuple(t%2 for t in v[x]) for x in group})==1
 print('PASS common parity',group)
