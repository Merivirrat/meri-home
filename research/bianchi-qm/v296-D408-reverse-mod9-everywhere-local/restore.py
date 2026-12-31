"""Restore the pinned source only into a local ignored file."""
from pathlib import Path
import hashlib,json,sys
b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()=="78b3dc62c3c7d65cca17cd990581f125bd557913"
row=next(l for l in b.decode().splitlines() if l.split()[:3]==["2.0.408.1","81.1","a"])
ap=json.loads(row.split()[-1]);assert len(ap)==25
Path("private-ap.gp").write_text("AP="+str(ap)+";\n")
