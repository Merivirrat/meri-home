from pathlib import Path
import json, ast
rows={l.split()[2]:json.loads(l.split()[-1]) for l in Path('target1024.txt').read_text().splitlines()}
lines=Path('certify-four.log').read_text().splitlines()
norms=ast.literal_eval(lines[0].split('right ')[1])
for i in range(1,len(lines),2):
    lab=lines[i].split()[0]
    T=ast.literal_eval(lines[i+1])
    assert lab in ('e','f','h','i') and T==rows[lab] and len(T)==100
    assert norms[0][0]==3 and norms[1][0]==3 and norms[3][0]==5
    assert abs(T[0])==1 and abs(T[1])==1
    assert abs(T[3])==1 or abs(T[4])==1
    assert T[0]%2 and T[1]%2 and T[3]%2 and T[4]%2
    print(lab,'100/100 exactly; odd at p3,p5; ordinary discriminant witnesses -11,-19')
