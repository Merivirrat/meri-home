from pathlib import Path
import ast,json
rows={l.split()[1]+'-'+l.split()[2]:json.loads(l.split()[-1]) for l in Path('targets.txt').read_text().splitlines()}
labs=list(rows);levels={l.split()[0]:l.split(' H ')[1].split(' S ')[0] for l in Path('levels.log').read_text().splitlines()}
hits=[]
for l in Path('batch.log').read_text().splitlines():
 if not l.startswith('hit'):continue
 _,lev,s=l.split(' ',2);j=s.index(']')+1;e=ast.literal_eval(s[:j]);labels=ast.literal_eval(s[j:].strip());hits.append((lev,e,labels))
with open('data.gp','w') as f:
 f.write('Labs='+json.dumps(labs)+';\nTraces='+json.dumps(list(rows.values()))+';\n')
 f.write('Jv=['+','.join(levels[l.split('-')[0]] for l in labs)+'];\n')
 f.write('Hits=['+','.join('['+levels[lev]+','+json.dumps(e)+','+json.dumps([labs.index(l)+1 for l in ls])+']' for lev,e,ls in hits)+'];\n')
print(len(hits),'h hits for',len(set(l for _,_,ls in hits for l in ls)),'labels')
