from pathlib import Path
import re
rs={}
for l in Path('targets.txt').read_text().splitlines():
 t=l.split();D=int(t[0].split('.')[2]);lab=t[1]+'-'+t[2];rs[D,lab]=t[-1]
s='data=Map();\n'
for (d,lab),v in rs.items():s+=f'mapput(data,[{d},"{lab}"],{v});\n'
s+='ideals=Map();\n'
for l in Path('targets.txt').read_text().splitlines():
 t=l.split();D=int(t[0].split('.')[2]);lab=t[1]+'-'+t[2];J=t[3].strip('()').split(',')
 J=[re.sub(r'(\d)a',r'\1*y',z).replace('a','y') for z in J]
 s+=f'mapput(ideals,[{D},"{lab}"],[{",".join(J)}]);\n'
Path('data.gp').write_text(s)
