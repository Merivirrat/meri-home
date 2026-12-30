from pathlib import Path
import json,re
models={}
for l in Path('models-all.tsv').read_text().splitlines()[1:]:
 d,lab,coef=l.split('\t');models[int(d),lab]=coef
for D in (31,59):
 rows={l.split()[1]+'-'+l.split()[2]:l.split() for l in Path(f'd{D}.txt').read_text().splitlines()}
 labs=sorted(rows);M=['['+models[D,l]+']' for l in labs];T=[rows[l][-1] for l in labs]
 J=['idealhnf(K,'+re.sub(r'(\d)a',r'\1*a',rows[l][3][1:-1])+')' for l in labs]
 Path(f'data-{D}.gp').write_text('Models=['+','.join(M)+'];\nLabs='+json.dumps(labs)+';\nTraces=['+','.join(T)+'];\nJv=['+','.join(J)+'];\n')
