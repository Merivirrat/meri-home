import hashlib,json,os,urllib.request
from pathlib import Path
import sympy as S
pin="73d00de01edf963b8ed144f0ac8a9f9460155a96"
rel="newforms/newforms.643.1-100"
p=Path(os.environ.get("BIANCHI_DATA","/tmp/bianchi-source-pinned-v445"))/rel
b=p.read_bytes() if p.exists() else urllib.request.urlopen(f"https://raw.githubusercontent.com/JohnCremona/bianchi-data/{pin}/{rel}").read()
assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()=="9fd72498839ab4eef92131189606987474d3aed0"
assert S.kronecker_symbol(-643,2)==-1 and S.kronecker_symbol(-643,3)==-1
R=[l.split() for l in b.decode().splitlines() if l.split()[1] in ("1.1","81.1") and l.split()[2] in ("a","b")]
assert len(R)==4
for w in R:
 assert w[5:7]==["0","0"] and int(w[1].split(".")[0])%2!=0
 t=json.loads(w[-1])[0] # first norm is 4: both smaller rational primes inert
 assert t==1 and t*t!=4*4
 print("-".join(w[:3]),"good inert coefficient place norm 4, Satake discriminant",t*t-16)
print("Pinned source local hypothesis PASS")
