import pathlib,json,sympy as S
here=pathlib.Path(__file__).resolve().parent;D=json.loads((here/'full3_R.json').read_text())
x=S.symbols('x');w=S.sqrt(-19);f=S.Poly(sum((S.Rational(a)+w*S.Rational(b))*x**i for i,(a,b) in enumerate(D['R_ascending'])),x,extension=w)
print('degree',f.degree(),'factor start',flush=True)
fac=f.factor_list()[1];print('factor degrees',[(g.degree(),e)for g,e in fac],flush=True)
out=[]
for g,e in fac:
 cc=[]
 for c in reversed(g.monic().rep.to_list()):
  vals=c.to_list();vals=[S.Rational(0)]*(2-len(vals))+vals
  cc.append([str(vals[1]),str(vals[0])])
 out.append({'degree':g.degree(),'coefficients_ascending':cc})
(here/'full3_factors.json').write_text(json.dumps(out,indent=2)+'\n')
