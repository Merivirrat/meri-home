import sympy as S
from itertools import combinations
t,r,l=S.symbols('t r l')
# v88 rational control, homogeneous rows (x,y,Z)
lines=[S.Matrix(v) for v in [(0,1,0),(0,1,-1),(1,1,2),(1,0,0),(1,0,-6),(27,-361,-146)]]
def proj_eval(f,t0):
 num,den=S.fraction(S.cancel(f))
 if t0==S.oo:
  N,D=S.Poly(num,t),S.Poly(den,t)
  return S.oo if N.degree()>D.degree() else (S.Rational(0) if N.degree()<D.degree() else N.LC()/D.LC())
 de=den.subs(t,t0)
 return S.oo if de==0 else S.simplify(num.subs(t,t0)/de)
for pair in combinations(range(6),2):
 O=lines[pair[0]].cross(lines[pair[1]])
 if O[2]==0:continue
 O=O/O[2];x0,y0=O[:2]
 # x=x0+r, y=y0+t*r, so r=∞ direction Z=0; selected line t=-a/b or inf.
 ids=[i for i in range(6) if i not in pair]
 R=[]
 for i in ids:
  a,b,c=lines[i]
  R.append(S.cancel(-(a*x0+b*y0+c)/(a+b*t)))
 r1,r2,r3,r4=R
 if not all(z not in (S.zoo,S.oo) for z in R):continue
 lam=S.factor((r2-r3)*(r4-r1)/((r2-r1)*(r4-r3)))
 num,den=S.fraction(lam);D=S.factor(S.discriminant(num-l*den,t))
 if S.degree(D,l)!=2:continue
 u=[]
 for i in pair:
  a,b,c=lines[i]
  ti=-a/b if b else S.oo
  u.append(proj_eval(lam,ti))
 if S.oo in u or u[0]==u[1]:continue
 if any(D.subs(l,i)==0 for i in u):continue
 if any(D.subs(l,i)==0 for i in (0,1)) or S.LC(S.Poly(D,l))==0:continue
 if any(i in (0,1,S.oo) for i in u):continue
 print('pair',tuple(i+1 for i in pair),'remaining',tuple(i+1 for i in ids),'O',tuple(O),'lambda',lam,'critical discr',D,'u5/u6',u)
 e=S.factor(D*(l-u[0])*(l-u[1]))
 print('E: y² =',e)
 # choose scale so quartic polynomial with rational square leading? only Qbar needed.
 print('Eprime: v² =',S.factor((num-u[0]*den)*(num-u[1]*den)))
 print('disc E',S.factor(S.discriminant(e,l)))
 if pair==(4,5):break
