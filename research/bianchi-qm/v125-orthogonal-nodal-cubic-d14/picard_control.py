"""Exact rank-four local polynomial at the double-nodal-cubic p23 control."""
import sympy as S,json,pathlib,itertools,math
from nodal_cubic_axis import dot,cross
here=pathlib.Path(__file__).resolve().parent;D=json.loads((here/'pair_control.json').read_text());first=D['first'];p=first['p'];L=first['lines'];F=D['second']['F'];N=D['second']['node']
t,x=S.symbols('t x')
def char(a):return int(S.legendre_symbol(int(a)%p,p))
def sqpart(P):
 c,fac=S.factor_list(P);assert all(e%2==0 for f,e in fac);return int(c)%p
P1=[S.Poly(t*t-1,t,modulus=p),S.Poly(t*(t*t-1),t,modulus=p),S.Poly(1,t,modulus=p)]
def restrict(P):return S.Poly(S.prod(sum(a*q.as_expr()for a,q in zip(li,P))for li in L),t,modulus=p)
# second cubic normalization from node, exact.
mons=[(i,j,3-i-j)for i in range(4)for j in range(4-i)]
e=[(1,0,0),(0,1,0),(0,0,1)];U,V=next((a,b)for a,b in itertools.combinations(e,2)if dot(a,cross(b,N,p),p));Q=S.Matrix.hstack(S.Matrix(U),S.Matrix(V),S.Matrix(N))
A,B,C=S.symbols('A B C');coords=[sum(Q[i,j]*q for j,q in enumerate([A,B,C]))for i in range(3)]
g=S.Poly(sum(c*coords[0]**i*coords[1]**j*coords[2]**k for c,(i,j,k)in zip(F,mons)),A,B,C,modulus=p)
q2=S.Poly(sum(g.coeff_monomial(A**i*B**(2-i)*C)*t**i for i in range(3)),t,modulus=p)
q3=S.Poly(sum(g.coeff_monomial(A**i*B**(3-i))*t**i for i in range(4)),t,modulus=p)
V0=[t*q2.as_expr(),q2.as_expr(),-q3.as_expr()];P2=[S.Poly(sum(int(Q[i,j])*V0[j]for j in range(3)),t,modulus=p)for i in range(3)]
c1,c2=[sqpart(restrict(P))for P in (P1,P2)];eps=[char(c1),char(c2)];print('axis signs',eps,c1,c2)
disc=math.prod(dot(a,cross(b,c,p),p)for a,b,c in itertools.combinations(L,3))%p;assert disc
det=char(disc)*eps[0]*eps[1];print('normalized T determinant sign',det)
l=[0]+[char(i)for i in range(1,p)]
def sum1():
 out=0
 for a,b in itertools.product(range(p),repeat=2):out+=l[math.prod(dot(li,(a,b,1),p)for li in L)%p]
 for a in range(p):out+=l[math.prod(dot(li,(a,1,0),p)for li in L)%p]
 return out+l[math.prod(li[0]for li in L)%p]
d=next(i for i in range(2,p)if l[i]==-1);q=p*p
def mul(a,b):
 x,y=a%p,a//p;u,v=b%p,b//p;return (x*u+d*y*v)%p+p*((x*v+y*u)%p)
def lin(li,a,b,z):
 x,y=a%p,a//p;u,v=b%p,b//p;return (li[0]*x+li[1]*u+li[2]*z)%p+p*((li[0]*y+li[1]*v)%p)
def chi(a):return l[(a%p)**2%p-d*(a//p)**2%p if False else ((a%p)**2-d*(a//p)**2)%p]
def eval2(a,b,z):
 h=1
 for li in L:h=mul(h,lin(li,a,b,z))
 return chi(h)
S1=sum1();S2=sum(eval2(a,b,1)for a,b in itertools.product(range(q),repeat=2))+sum(eval2(a,1,0)for a in range(q))+eval2(1,0,0)
T1=S1-p*sum(eps);T2=S2-2*q;e2=(T1*T1-T2)//2;assert (T1*T1-T2)%2==0
P=x**4-T1*x**3+e2*x*x-det*p*p*T1*x+det*p**4
print('S1,S2',S1,S2,'t1,t2',T1,T2,'Euler',S.factor(P))
norm=S.Poly(S.expand(P.subs(x,p*x)/p**4),x,domain=S.QQ)
# if roots of unity, cyclotomic degree≤4 => orders1,2,3,4,5,6,8,10,12
cyc=[n for n in range(1,40)if S.totient(n)<=4];bad=[n for n in cyc if S.gcd(norm,S.Poly(S.cyclotomic_poly(n,x),x,domain=S.QQ)).degree()>0]
print('normalized cyclotomic factors orders',bad)
if not bad:print('geometric Picard rank exactly18 for any characteristic-zero good lift preserving the axes')
(here/'picard_certificate.json').write_text(json.dumps({'p':p,'eps':eps,'det':det,'S1':S1,'S2':S2,'t1':T1,'t2':T2,'e2':e2,'P':str(P),'cyclotomic_orders':bad},indent=2)+'\n')
