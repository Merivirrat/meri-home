import sympy as s,json,glob
from pathlib import Path
u=s.symbols('u')
data=[]
for i in range(1,14):
 p=Path('quartic-'+str(i)+'.json')
 if not p.exists():p=Path('parallel-quartic-'+str(i)+'.json')
 d=json.loads(p.read_text())
 data.append(d)
points=data[0]['points']
assert all(d['points']==points for d in data)
polys=[]
for j,(a,b,k) in enumerate(points):
 f=s.Poly(s.interpolate([(-i,d['gcd']*d['primitive_coefficients'][j]) for i,d in enumerate(data,1)],u),u,domain=s.ZZ)
 assert f.degree()<=8+k
 polys.append(f)
import functools
common=functools.reduce(lambda a,b:a.gcd(b),polys)
print('common',s.factor(common.as_expr()))
primitive=[f.exquo(common) for f in polys]
for m,f in zip(points,primitive):print(tuple(m),s.factor(f.as_expr()))
out={'samples':data,'sample_parameters':list(range(-1,-14,-1)),'common_factor':str(common.as_expr()),'coefficients':[{'monomial':m,'polynomial':str(f.as_expr())} for m,f in zip(points,primitive)]}
Path('family.json').write_text(json.dumps(out,indent=2)+'\n')
