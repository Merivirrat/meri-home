import ast,itertools
from pathlib import Path
rows=[ast.literal_eval(l) for l in Path('livne-rational2.log').read_text().splitlines() if l.startswith('[')]
mon=[m for d in (1,2,3) for m in itertools.combinations(range(5),d)]
for k in (1,2,3):
    sel=[r for r in rows if r[0]==k]; basis={}; chosen=[]
    for r in sel:
        n=sum((all(r[-1][i] for i in m))<<j for j,m in enumerate(mon))
        while n:
            t=n.bit_length()-1
            if t in basis:n^=basis[t]
            else:basis[t]=n;chosen.append(r);break
    print(k,'rows',len(sel),'rank',len(basis),'expected',len(mon),'selected',chosen)
    assert len(basis)==25
