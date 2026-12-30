from pathlib import Path
from itertools import combinations
import ast
rows=[];loc={}
for l in Path('verify.log').read_text().splitlines():
    if l.startswith('['): rows.append(ast.literal_eval(l))
    elif l.startswith('local '):
        r=ast.literal_eval(l[6:]);loc[r[0]]=r
def rank(rs,n):
    mon=[m for d in (1,2,3) for m in combinations(range(n),d)]
    piv={}
    for r in rs:
        v=sum((all(r[-1][i] for i in m))<<j for j,m in enumerate(mon))
        while v:
            i=v.bit_length()-1
            if i in piv:v^=piv[i]
            else:piv[i]=v;break
    return len(piv),len(mon)
for k in range(1,10):
    rs=[r for r in rows if r[0]==k];n=len(rs[0][-1])
    a,b=rank(rs,n);c,_=rank(rs+([loc[k]] if k in loc else []),n)
    print(k,len(rs),'dimension',n,'good',a,b,'augmented',c,b)
    assert c==b
    assert a==b-(k in loc)
print('PASS')
