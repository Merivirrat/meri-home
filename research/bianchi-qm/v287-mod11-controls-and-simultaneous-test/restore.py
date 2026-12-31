"""Restore private computation input from independently fetched pinned
upstream files; do not redistribute the raw rows."""
import hashlib,json,sys
from pathlib import Path
pins=[
 ('D43','newforms.43.1-15000','5bd81959919a64a5429788386a3f993cb8ac7a33','256.1'),
 ('D228','newforms.57.1-100','990de9a7420b07d7a8394d26acaba5369c7ad57c','81.1')]
if len(sys.argv)!=3:raise SystemExit('usage: python restore.py path-to-newforms.43.1-15000 path-to-newforms.57.1-100')
out={}
for (key,name,want,lev),arg in zip(pins,sys.argv[1:]):
    b=Path(arg).read_bytes();have=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    assert have==want,(name,have,want)
    out[key]=[l for l in b.decode().splitlines() if l.split()[1]==lev]
    assert len(out[key])==6 and [l.split()[2] for l in out[key]]==list('abcdef')
    print(key,have,len(out[key]))
Path('private-input.json').write_text(json.dumps(out))
