"""Check the complete p23 pair list against the exact global orbit."""
import json,re,ast
from pathlib import Path
base=Path(__file__).parent
exec((base/'D516-coefficient-adaptive.py').read_text().split('surv=None;maps={}')[0])
d=json.loads((base/'D516-coeff-survivors.json').read_text())
B,_,_=process(23,d['modulus'],{tuple(c) for c in d['classes']})
assert len(B)==12
off={r for r in B if r[0]!=r[1]}
assert len(off)==4
diagline=next(l for l in (base/'D516-rational-23mixed.log').read_text().splitlines() if l.startswith('FINAL mixed '))
diag={tuple(map(tuple,r)) for r in ast.literal_eval(diagline.split('pairs ',1)[1])}
assert len(diag)==2 and all(a==b for a,b in diag)
known=set()
for line in (base/'D516-orbit.log').read_text().splitlines():
    m=re.match(r'p23 orbit \d+ sign -?\d+ plus (\[.*?\]) minus (\[.*?\])$',line)
    if m:
        a,b=map(ast.literal_eval,m.groups());known.add(((1,*a),(1,*b)))
assert len(known)==6 and off|diag==known
print('Final 6 product residue discs are exactly the exact six global orbit points; all other discs excluded.')
