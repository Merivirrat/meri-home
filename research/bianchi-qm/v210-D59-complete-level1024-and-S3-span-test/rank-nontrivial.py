import ast
from pathlib import Path
rows=[ast.literal_eval(l) for l in Path('livne-S3.log').read_text().splitlines() if l.startswith('[')]
for typ in (2,3,0):
    basis={}; chosen=[]
    for r in rows:
        if (typ and r[3]!=typ) or (not typ and r[3]==1):continue
        v=sum(x<<i for i,x in enumerate(r[-1]))
        while v:
            k=v.bit_length()-1
            if k in basis:v^=basis[k]
            else:basis[k]=v;chosen.append(r);break
    print('order',typ or '2+3','rank',len(basis),'selected',chosen)
    if typ==0:assert len(basis)==9
