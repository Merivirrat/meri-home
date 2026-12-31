"""Exact Frobenius comparison within the complete Cremona conductor bound.
Reads publicly pinned input shards on demand; no raw third-party data in the package.
Optional argument: path to local shard cache, outside publication."""
from pathlib import Path
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
import ast,hashlib,sys
PIN='6fedd3ab463a70e52061ebc0b04832ad19fd2e01'
Ns={2**a*5**b*7**c for a in range(9) for b in range(3) for c in range(3)}
bins=sorted({n//10000 for n in Ns})
def get(i):
    fn='allcurves.%05d-%05d'%(10000*i,10000*i+9999)
    path=Path(sys.argv[1])/fn if len(sys.argv)>1 else None
    if path and path.exists():data=path.read_bytes()
    else:
        with urlopen(f'https://raw.githubusercontent.com/JohnCremona/ecdata/{PIN}/allcurves/{fn}',timeout=45) as r:data=r.read()
        if path:path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
    rows=[]
    for line in data.decode().splitlines():
        N,t,j,co,r,tor=line.split()
        if j=='1' and int(N) in Ns:rows.append((N+t,ast.literal_eval(co)))
    return fn,hashlib.sha256(data).hexdigest(),rows
ps=[3,11,13,17,19,23,29,31,37,41,43,47]
def trace(p,coeff):
    a,b,c,d,e=coeff
    return -sum(leg(((a*i+c)**2+4*(i**3+b*i*i+d*i+e))%p,p) for i in range(p))
def leg(a,p):
    t=pow(a%p,(p-1)//2,p);return 0 if not t else 1 if t==1 else -1
def ap(p):
    # smooth even sextic: two geometric infinity points, 1+(-/p) rational
    trZ=-leg(5,p)-sum(leg(5*i*(i*i+36*i+1024)*(i**3+24*i*i+692*i-5488),p) for i in range(p))
    return trZ-trace(p,[0,13,0,128,0])
with ThreadPoolExecutor(max_workers=4) as ex:
    rows=[]
    for fn,sha,r in ex.map(get,bins):
        rows.extend(r);print(fn,sha,len(r),flush=True)
print('level divisors',len(Ns),'candidate rational isogeny classes',len(rows))
L=rows[:]; assert len({l for l,_ in rows})==len(rows)
for p in ps:
    t=ap(p);L=[row for row in L if trace(p,row[1])==t];print(p,t,len(L))
print('surviving:',L);assert L==[('350e',[1,-1,0,-4492,126416])]
print('PASS')
