"""Restore only local target rows from the pinned upstream table."""
import hashlib,json,sys
from pathlib import Path
if len(sys.argv)!=2:raise SystemExit('usage: python restore.py newforms.102.1-100')
b=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
assert sha=='78b3dc62c3c7d65cca17cd990581f125bd557913',sha
ls=[l for l in b.decode().splitlines() if l.split()[1]=='81.1']
assert [l.split()[2] for l in ls]==list('abcde')
Path('private-row.json').write_text(json.dumps(ls))
print('PASS pinned upstream blob, five rows')
