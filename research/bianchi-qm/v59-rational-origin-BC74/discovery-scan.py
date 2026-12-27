#!/usr/bin/env python3
# Bounded projective trace scan in PARI's public Cremona curve table.
import ast,gzip,json,math,collections,itertools,glob,pathlib,re,sys,functools
def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,math.isqrt(p)+1))]
PRIMES=primes(1000)
def fac(n):
    r=[]
    for p in PRIMES:
        if p*p>n:break
        if n%p==0:
            e=0
            while n%p==0:n//=p;e+=1
            r.append((p,e))
    if n>1:r.append((n,1))
    return r
def kronecker(D,p):
    if p==2:return 0 if D%2==0 else (1 if D%8 in [1,7] else -1)
    a=pow(D%p,(p-1)//2,p)
    return -1 if a==p-1 else a
def spec(D,r):
    # Each split p contributes two adjacent Norm p primes. We only use squares.
    N=int(r['level'].split('.')[0])
    places=[]
    for p in PRIMES:
        x=kronecker(-D,p)
        places.extend([(p,p,x)]*(1+x) if x>=0 else [(p*p,p,x)])
    places.sort()
    assert len(places)>=len(r['aps'])
    d={}
    for (q,p,x),a in zip(places,r['aps']):
        if p in d or x==0 or N%p==0 or not isinstance(a,int):continue
        vals=[a*a] if x==1 else [2*p+a,2*p-a]
        sq=tuple(sorted(set(v for v in vals if v>=0 and math.isqrt(v)**2==v)))
        if not sq:raise ValueError((r['label'],p,a))
        d[p]=sq
    return tuple(sorted(d.items()))
rows=json.load(open("private-source.json"))
rows=[r for r in rows if abs(r['bc'])==1 and not r['cm']]
targets={}
for r in rows:
    try:s=spec(r['D'],r)
    except ValueError as e:
        print('NO RATIONAL PROJECTIVE POSSIBLE',e)
        continue
    N=int(r['level'].split('.')[0])
    key=(r['D'],N,s)
    targets.setdefault(key,[]).append(r['label'])
def nlevels(D,N):
    out=[1]
    for p,e in fac(D*N):
        emax={2:8,3:5}.get(p,2)
        out=[x*p**j for x in out for j in range(emax+1) if x*p**j<500000]
    return out
levs=collections.defaultdict(list)
for key in targets:
    D,N,s=key
    for n in nlevels(D,N):
        if n>=11:levs[n].append(key)
print('ROWS',len(rows),'PROJECTIVE GROUPS',len(targets),'LEVELS',len(levs),'FILES',len({n//1000 for n in levs}),flush=True)
@functools.lru_cache(None)
def ap_sq(A,p):
    a1,a2,a3,a4,a6=A
    if p==2:
        num=sum((y*y+a1*x*y+a3*y-x*x*x-a2*x*x-a4*x-a6)%p==0 for x in range(p) for y in range(p))+1
        return (p+1-num)**2
    c=0
    for x in range(p):
        d=((a1*x+a3)**2+4*(x*x*x+a2*x*x+a4*x+a6))%p
        if d:
            c+=1 if pow(d,(p-1)//2,p)==1 else -1
    return c*c
matches=collections.defaultdict(list)
datadir=pathlib.Path(__import__('os').environ.get('ELLDATA_DIR','deps/usr/share/pari/elldata'))
for i in sorted({n//1000 for n in levs}):
    dat=gzip.open(datadir/f"ell{i}.gz",'rt').read()
    for n,l,A in re.findall(r'"((\d+)[a-z]+1)",\[(-?\d+,-?\d+,-?\d+,-?\d+,-?\d+)\]',dat):
        n,l=int(l),n
        if n not in levs:continue
        A=tuple(map(int,A.split(',')))
        for key in levs[n]:
            s=key[2]
            if all(ap_sq(A,p) in vs for p,vs in s):
                matches[key].append([n,l,list(A)])
    if i%50==0: print('BLOCK',i,flush=True)
res=[]
for key,labels in targets.items():
    D,N,s=key
    m=matches[key]
    print('GROUP',D,N,labels,'matches',[(x[0],x[1]) for x in m],flush=True)
    res.append(dict(D=D,norm=N,labels=labels,matches=m))
json.dump(res,open('bc-rational-scan-results.json','w'),indent=2)
print('FINISH GROUPS',len(res),'MATCH GROUPS',sum(bool(r['matches']) for r in res),'MATCH LABELS',sum(len(r['labels']) for r in res if r['matches']))
