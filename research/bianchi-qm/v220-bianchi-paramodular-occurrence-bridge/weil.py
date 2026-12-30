from pathlib import Path
import sympy as s
a,x0,x1,y0,y1=s.symbols('a x0 x1 y0 y1');x=x0+a*x1;y=y0+a*y1
M={}
for l in Path('models-all.tsv').read_text().splitlines()[1:]:
 d,lab,cs=l.split('\t');M[int(d),lab]=cs.split(',')
def primitive(expr):
 p=s.Poly(expr,x0,x1,y0,y1,domain=s.QQ)
 _,pol=p.clear_denoms(convert=True)
 _,pol=pol.primitive()
 return s.expand(pol.as_expr())
with open('weil-models.tsv','w') as f:
 f.write('D_K_abs\tBianchi_label\tparamodular_level\tE_Weierstrass_coefficients\tAffine_equation_1=0\tAffine_equation_2=0\n')
 n=0
 for l in Path('lifts.tsv').read_text().splitlines()[1:]:
  d,lab,partner,N,level=l.split('\t');D=int(d)
  A1,A2,A3,A4,A6=map(lambda t:s.sympify(t,locals={'a':a}),M[D,lab]);c=(D+1)//4
  expr=y*y+A1*x*y+A3*y-x*x*x-A2*x*x-A4*x-A6
  red=s.rem(s.expand(expr),a*a-a+c,a)
  e0=primitive(red.coeff(a,0));e1=primitive(red.coeff(a,1))
  assert e0!=0 and e1!=0
  f.write('\t'.join((d,lab,level,','.join(M[D,lab]),str(e0),str(e1)))+'\n')
  n+=1
print('explicit affine Weil restriction pairs',n)
