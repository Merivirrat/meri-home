import ast,itertools
from pathlib import Path
rows=[ast.literal_eval(x) for x in Path('livne-line.log').read_text().splitlines() if x.startswith('[')]
mon=[a for k in (1,2,3) for a in itertools.combinations(range(5),k)]
basis={}; chosen=[]
for row in rows:
    bits=row[-1]
    n=sum((all(bits[i] for i in m))<<j for j,m in enumerate(mon))
    while n:
        k=n.bit_length()-1
        if k in basis:n^=basis[k]
        else:
            basis[k]=n;chosen.append(row);break
print('rows',len(rows),'rank',len(basis),'max',len(mon))
print('selected',chosen)
