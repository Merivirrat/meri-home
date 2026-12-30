from pathlib import Path
import json,ast
rows={}
for l in Path('targets.txt').read_text().splitlines():
    t=l.split(); rows[t[1]+'-'+t[2]]=json.loads(t[-1])
primes=ast.literal_eval(Path('primes.txt').read_text())
levels={}
for l in Path('levels.log').read_text().splitlines():
    level=l.split()[0]; levels[level]=2 if 'p5 [0, 1]' in l else 1
def ap(p,h):
    # E_h rational 2-point y^2=x^3+(h+64)x^2+16(h+64)x
    j=pow(h+16,3,p)*pow(h,-1,p)%p
    if j in (0,1728%p) or (h+64)%p==0:return None
    chars=[0]*p
    for x in range(1,p):chars[x]=1 if pow(x,(p-1)//2,p)==1 else -1
    return abs(sum(chars[(x*x*x+(h+64)*x*x+16*(h+64)*x)%p] for x in range(p)))
for side in [1,2]:
    labels=[l for l in rows if levels[l.split('-')[0]]==side]
    full=(1<<len(labels))-1
    print('support side',side,'labels',len(labels))
    probes=[]
    for i,(q,b,p,f) in enumerate(primes):
        if p in (2,5) or f!=1:continue
        a=(-b)%p; z=-3 if side==1 else -1
        G=[(1-a)%p,2%p,(z-a)%p,p-1]
        if not all(G): raise RuntimeError('bad support')
        mask=[0]*p
        for h in range(1,p):
            T=ap(p,h)
            mask[h]=full if T is None else sum((abs(rows[l][i])==T)<<r for r,l in enumerate(labels))
        powers=[{e:pow(g,e,p) for e in range(-100,101)} for g in G]
        probes.append((p,mask,powers,i))
    # n1,n2,n3,n4: generator valuation matrix [[3,1,c,0],[0,1,0,0],[0,0,1,0]]
    coeff=2 if side==1 else 1
    counts=[0]*len(probes); raw=0; matches=[]
    for v1 in range(-30,7):
        for v2 in range(-30,43):
            for v5 in range(-12,13):
                if not v5:continue
                z=v1-v2-coeff*v5
                if z%3:continue
                for s in [0,1]:
                    e=[z//3,v2,v5,s];raw+=1;bits=full
                    for k,(p,mask,powers,idx) in enumerate(probes):
                        h=1
                        for j in range(4):h=h*powers[j][e[j]]%p
                        bits &= mask[h]
                        if not bits:break
                        counts[k]+=1
                    if bits:
                        labs=[l for j,l in enumerate(labels) if bits>>j&1]
                        matches.append((e,labs))
    print('raw',raw,'probe counts',counts,'matches',len(matches))
    for e,l in matches:print('hit',side,e,l)
