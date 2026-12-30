from pathlib import Path
import ast,json
rows={l.split()[1]+'-'+l.split()[2]:json.loads(l.split()[-1]) for l in Path('targets.txt').read_text().splitlines()}
lines=Path('verify-models.log').read_text().splitlines()
prime=ast.literal_eval(lines[0].split('labels ')[1])
PL=[5,19,29,41,53,59,71,79,107,11]
for i in range(1,len(lines),2):
    lab=lines[i].split()[0];T=ast.literal_eval(lines[i+1]);assert rows[lab]==T
    ps=PL if lab.startswith('1071') else [5,7]
    for p in ps:
        idx=[j for j,t in enumerate(prime) if t[0]==p or t[0]==p*p]
        assert idx and all(T[j]%2==0 for j in idx)
    if lab.startswith(('1071.6','1071.7','1143.3','1143.4')):
        b=0 if lab.startswith(('1071.6','1143.3')) else 2
        r=prime.index([3,b]);U=T[r]
        assert U==(-1 if lab.startswith('1071') else 1)
        print(lab,'100/100; residual probes even; local U at P3 b=',b,'=',U)
    else:print(lab,'100/100; residual probes even')
print('PASS')
