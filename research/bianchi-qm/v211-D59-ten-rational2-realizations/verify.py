from pathlib import Path
import ast,json
rows={l.split()[1]+'-'+l.split()[2]:json.loads(l.split()[-1]) for l in Path('targets.txt').read_text().splitlines()}
lines=Path('verify-models.log').read_text().splitlines()
prime=ast.literal_eval(lines[0].split('labels ')[1])
PL={'1020':[7,19,29],'1140':[7,17,29],'1200':[7,17,19]}
for i in range(1,len(lines),2):
    lab=lines[i].split()[0];T=ast.literal_eval(lines[i+1]);assert rows[lab]==T
    for p in PL[lab.split('.')[0]]:
        idx=[j for j,t in enumerate(prime) if t[0]==p or t[0]==p*p]
        assert idx and all(T[j]%2==0 for j in idx)
    print(lab,'100/100; complete chosen rational primes even')
print('PASS')
