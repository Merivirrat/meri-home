"""Read the pinned bianchi-data newforms.31.1-5120 file; do not copy it into the release."""
import ast, sys
from pathlib import Path
f=Path(sys.argv[1])
line=next(l for l in f.read_text().splitlines() if l.startswith("2.0.31.1 5050.10 c "))
tr=ast.literal_eval(line.rsplit(" x ",1)[1])
p=ast.literal_eval(Path("prime-order.txt").read_text())
assert len(tr)==len(p)==100
Path("source-traces.gp").write_text("PALL="+str(p)+";\nTRALL="+str(tr)+";\n")
