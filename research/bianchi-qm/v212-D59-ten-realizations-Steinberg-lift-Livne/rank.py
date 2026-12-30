import ast,itertools
from pathlib import Path
rows=[ast.literal_eval(l) for l in Path('livne.log').read_text().splitlines() if l.startswith('[')]
for k in (1,2,3):
    sel=[r for r in rows if r[0]==k];n=len(sel[0][-1]);mon=[m for d in (1,2,3) for m in itertools.combinations(range(n),d)]
    basis={};chosen=[]
    for r in sel:
        v=sum((all(r[-1][i] for i in m))<<j for j,m in enumerate(mon))
        while v:
            t=v.bit_length()-1
            if t in basis:v^=basis[t]
            else:basis[t]=v;chosen.append(r);break
    free=[i for i in range(len(mon)) if i not in basis]
    ker=[]
    for f in free:
        v=1<<f
        for t in sorted(basis):
            if (basis[t]&v).bit_count()%2:v^=1<<t
        ker.append([tuple(i+1 for i in mon[j]) for j in range(len(mon)) if (v>>j)&1])
    print(k,'rows',len(sel),'rank',len(basis),'expected',len(mon),'kernel',ker,'selected',chosen)
    if k==1:assert not free
    else:assert ker==[[(1,),(1,2),(1,3),(1,2,3)]]
