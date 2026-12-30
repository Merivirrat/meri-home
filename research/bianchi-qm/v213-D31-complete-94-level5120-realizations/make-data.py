from pathlib import Path
import ast,json
hits=[]
for l in Path('batch.log').read_text().splitlines():
    if not l.startswith('hit '):continue
    _,side,rest=l.split(' ',2);p=rest.index(']')+1;e=ast.literal_eval(rest[:p]);labels=ast.literal_eval(rest[p:].strip()); hits.append([int(side),e,labels])
rows={l.split()[1]+'-'+l.split()[2]:json.loads(l.split()[-1]) for l in Path('targets.txt').read_text().splitlines()}
labels=list(rows)
with open('data.gp','w') as f:
    f.write('Labs='+json.dumps(labels)+';\n')
    f.write('Traces='+json.dumps(list(rows.values()))+';\n')
    f.write('Hits='+json.dumps([[s,e,[labels.index(l)+1 for l in lab]] for s,e,lab in hits])+';\n')
print('h hits',len(hits),'distinct labels',len(set(l for s,e,ls in hits for l in ls)))
