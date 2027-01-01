"""Independent source-only PGL2(7) labeling from an unmarked degree-eight polynomial."""
from itertools import product,permutations
from math import prod,isqrt
from pathlib import Path
from subprocess import run
import ast, os, shutil
import sympy as s
D=Path("bianchi-mod7-axis-quartic")
x=s.symbols("x")
P=s.Poly(s.sympify((D/"line-data.gp").read_text().split("=")[1].strip().rstrip(";").replace("^","**")),x)
pts=[(1,k) for k in range(7)]+[(0,1)]
def index(a,b):
    return 7 if not a%7 else (b*pow(a%7,-1,7))%7
G={tuple(index(a*u+b*v,c*u+d*v) for u,v in pts) for a,b,c,d in product(range(7),repeat=4) if (a*d-b*c)%7}
assert len(G)==336
def block_orbit(block):
    return tuple(sorted({tuple(sorted(g[i] for i in block)) for g in G}))
blocks=block_orbit((0,1,3,7))
assert len(blocks)==28
def image_blocks(g):return tuple(sorted(tuple(sorted(g[i] for i in b)) for b in blocks))
patterns={}
for g in permutations(range(8)):
    patterns.setdefault(image_blocks(g),g)
assert len(patterns)==120
assert {g for g in permutations(range(8)) if image_blocks(g)==blocks}==G
disc=int(s.discriminant(P));assert disc%(-7)==0
c=isqrt(disc//(-7));assert -7*c*c==disc
B=1
while B**8<=sum(abs(int(P.nth(i)))*B**i for i in range(8)):B*=2
bound=len(blocks)*B**4
print("PGL order",len(G),"block orbit",len(blocks),"coset patterns",len(patterns),"bound",bound,"disc square root divisor",c)
# Fully split primes are found using P8 only; no division polynomial, curve, or Weil pairing.
default_gp=Path("tools-pari/installed/usr/bin/gp")
gp=os.environ.get("GP") or (str(default_gp.resolve()) if default_gp.is_file() else shutil.which("gp"))
assert gp, "PARI/GP not found"
query='P8='+str(P.as_expr()).replace("**","^")+';forprime(p=10^7,10^7+3000000, r=polrootsmod(P8,p); if(#r==8 && p%7==1, print([p,Vec(lift(r))])));quit()\n'
raw=run([str(gp),"-fq"],input=query,text=True,capture_output=True,check=True)
rows=[ast.literal_eval(t) for t in raw.stdout.splitlines() if t.startswith("[")]
assert len(rows)>12
cand=None;M=1
for p,roots in rows[:10]:
    assert len(set(roots))==8 and all(int(P.eval(a))%p==0 for a in roots)
    values={sum(prod(roots[i] for i in b) for b in bs)%p for bs in patterns}
    if cand is None:
        cand=values;M=p;continue
    # enumerate all values modulo M*p; prune those with no integral lift in range.
    z={}
    inv=pow(M,-1,p)
    mod=M*p
    for a in cand:
        for b in values:
            t=(a+M*((b-a)*inv%p))%mod
            t=min(t,t-mod,key=abs)
            if abs(t)<=bound:z[t%mod]=1
    cand=set(z);M=mod
    print("prime",p,"distinct design values",len(values),"CRT modulus",M,"candidates",len(cand))
    if M>2*bound and len(cand)==1:break
assert M>2*bound and len(cand)==1
v=next(iter(cand));value=min(v,v-M,key=abs)
print("unique invariant",value)
# For all subsequent split primes, the determinant-sign marking from the Vandermonde is canonical.
n=0
for p,roots in rows[:100]:
    lab=[g for bs,g in patterns.items() if sum(prod(roots[i] for i in b) for b in bs)%p==value%p]
    assert lab
    if len(lab)!=1:continue
    bet=[roots[i] for i in lab[0]]
    delta=prod(bet[j]-bet[i] for i in range(8) for j in range(i+1,8))%p
    assert c%p
    sq=delta*pow(c,-1,p)%p
    assert (sq*sq+7)%p==0
    n+=1
print("PASS unmarked source-only labels, unique cosets",n,"of",min(100,len(rows)))
def gp_vec(a):return str(a)
with (D/"block-data.gp").open("w") as out:
    out.write("blockcosets="+gp_vec([[i+1 for i in g] for g in patterns.values()])+";\n")
    out.write("blockdesign="+gp_vec([[i+1 for i in b] for b in blocks])+";\n")
    out.write("blockvalue="+str(value)+";\n")
    out.write("blockdiscroot="+str(c)+";\n")
