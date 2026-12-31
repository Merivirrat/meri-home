import sympy as S
x,h,U,V=S.symbols('x h U V')
a,b,c,d=S.symbols('a b c d')
q1=U**2+3*(x*x-2*x*h+33*h*h)
q2=V**2+3*(x*x+10*x*h+105*h*h)
N=9*(x*x+15*h*h)-(x+h)*U
D=2*(x-5*h)*V-(x+h)*U
for l in [-1,S.Rational(-5,2),-4,S.Rational(-5,8)]:
 print(l,S.factor(l*q1+q2))
def test_line(label,sub,pars,param):
 ss={x:sub[0],h:sub[1],U:sub[2],V:sub[3]}
 pol=[S.Poly(k.subs(ss,simultaneous=True).expand(),*pars) for k in [q1,N,D]]
 mon=[pars[0]**2,pars[0]*pars[1],pars[1]**2]
 mat=S.Matrix([[p.coeff_monomial(m) for m in mon] for p in pol])
 det=S.factor(mat.det())
 print(label,'det =',det)
 print('mat=',mat)
 if det==0:return
 p=S.Poly(det,*param)
 print('fact=',S.factor_list(det))
 for k in S.factor_list(det)[1]:
  if S.Poly(k[0],*param).total_degree()==1:
   aa,bb=[S.Poly(k[0],*param).coeff_monomial(i) for i in param]
   pair={param[0]:bb,param[1]:-aa}
   print('ruling',pair,'matrix',mat.subs(pair),'Q1',pol[0].as_expr().subs(pair))
   row=mat.subs(pair)
   v=row.T.nullspace()
   print('null',v,' t=',[S.simplify(-r[2]/r[1]) for r in v if r[1]!=0])
# λ−1
sub=[-b*c/6-a*d,a*d/6,(b*d-a*c)/2,(b*d+a*c)/2]
assert S.expand((-q1+q2).subs(dict(zip([x,h,U,V],sub)),simultaneous=True))==0
test_line('minus1 ruling 1',sub,[c,d],[a,b])
test_line('minus1 ruling 2',sub,[a,b],[c,d])
# λ−4 rank 3: V^2=(2U)^2+(3(x−3h))^2
# V= (a²+b²)c, 2U=(a²−b²)c, 3(x−3h)=2ab*c, h=d
sub=[3*d+2*a*b*c/3,d,(a*a-b*b)*c/2,(a*a+b*b)*c]
assert S.expand((-4*q1+q2).subs(dict(zip([x,h,U,V],sub)),simultaneous=True))==0
test_line('minus4 rank3',sub,[c,d],[a,b])
# Direct exclusion of rational points from all other candidate quadrics:
# lambda=0, infinity: real positive semidefinite rank3.
# lambda=1/2,5: real positive definite.
# lambda=-5/8: 5 U^2 =8 V^2+9(x+15h)^2.
# lambda=-5/2: 5 U^2+9(x-5h)^2=2 V^2+360 h^2.
# Modulo 5 and then 25 both last two force primitive vector to be divisible by 5.
print('Projective modular obstructions:')
for name,f,p,pars in [
 ('minus1 ruling1',243*a**4+32*a**3*b-18*a*a*b*b-b**4,5,(a,b)),
 ('minus1 ruling2',3*c**4+54*c*c*d*d+32*c*d**3-153*d**4,11,(c,d)),
 ('minus4 rank3',3*a**4+4*a**3*b-36*a*a*b*b-4*a*b**3+b**4,5,(a,b))]:
 assert all(f.subs({pars[0]:i,pars[1]:j})%p for i,j in [(i,1) for i in range(p)]+[(1,0)])
 print('PASS',name,p)
for z,m,k in [(2,3,lambda a,b:2*a**4+37*a*a*b*b+80*b**4),
              (3,16,lambda a,b:3*a**4-74*a*a*b*b+243*b**4)]:
 sq={i*i%m for i in range(m)}
 import math
 assert all(k(i,j)%m not in sq for i in range(m) for j in range(m) if math.gcd(math.gcd(i,j),m)==1)
 print('PASS 2-descent class',z,m)
for p in [7,11,13]:
 card=1+sum(sum((y*y-x*(x+5)*(x+32))%p==0 for y in range(p)) for x in range(p))
 assert card==12
 print('PASS torsion count',p,card)
