"""Certify no reduced geometric automorphisms by a good split reduction.
A Mobius transformation over an algebraic closure preserving a six-point
set of rational points is defined over the residue field and determined
by three images. Enumerate all 120 triples.
"""
import json,itertools,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def rd(D):return json.loads((ROOT/('v10' if D==183 else 'v11')/f'model{D}.json').read_text())['coef_ascending']
def prime(p):return p>=2 and all(p%q for q in range(2,math.isqrt(p)+1))
def val(f,x,p):
    v=0
    for a in f[::-1]:v=(v*x+a)%p
    return v
def invert(a,p):
    return pow(a%p,-1,p)
def z(u,v,w,x,p):
    # sends u,v,w to 0,1,infinity, including projective infinity None
    if x==w:return None
    return (x-u)*(v-w)*invert((x-w)*(v-u),p)%p
def zi(u,v,w,z,p):
    if z is None:return w
    A=(v-w)%p;B=(z*(v-u))%p
    return None if A==B else (A*u-B*w)*invert(A-B,p)%p
out=[]
for D in (183,1731,932):
    d=D if D!=932 else 233
    for p in range(7,15000):
        if not prime(p) or d%p==0:continue
        for s in range(p):
            if (s*s+d)%p:continue
            f=[(a+b*s)%p for a,b in rd(D)]
            if not f[-1]:continue
            roots=[u for u in range(p) if val(f,u,p)==0]
            if len(roots)!=6:continue
            src=roots[:3];ans=[]
            for tgt in itertools.permutations(roots,3):
                image=[zi(*tgt,z(*src,r,p),p) for r in roots]
                if set(image)==set(roots):ans.append(image)
            print(D,p,s,roots,'automorphisms',ans,flush=True)
            assert ans==[roots], (D,p,s,ans)
            out.append(dict(D=D,p=p,s=s,roots=roots,automorphisms=ans))
            break
        else:continue
        break
    else:raise ValueError('no certificate',D)
Path('audit_automorphisms.json').write_text(json.dumps(out,indent=2))
