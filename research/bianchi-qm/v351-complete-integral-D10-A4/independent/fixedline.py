"""Reproduce the two-quadric pencil, its surviving rational rulings and exact eliminations. SymPy."""
import sympy as s
x,z,k,u,v,L,M=s.symbols('x z k u v L M')
D=(x+1)**2*(x*x-2*x+33)
T=1728*(x-3)/D
red=lambda E:s.factor(s.cancel(E))
assert red(T-27+27*(x*x+15)**2/D)==0
assert red(4-2*T-4*(x-5)**2*(x*x+10*x+105)/D)==0
Q=s.Matrix([[L,0,0,0],[0,M,0,0],[0,0,3*(L+M),3*(5*M-L)],[0,0,3*(5*M-L),3*(33*L+105*M)]])
assert s.expand(Q.det()-36*L*M*(8*L+5*M)*(L+4*M))==0
print('det: ',s.factor(Q.det()))
def qi(l,a,b,c,d):
 p=s.Matrix([a,b,c,d]);return (p.T*Q.subs({L:l,M:1})*p)[0]
U,V=s.symbols('U V')
assert s.expand(2*qi(-s.Rational(5,2),U,V,x,z)-(2*V**2-9*(x-5*z)**2+5*(72*z**2-U**2)))==0
assert s.expand(8*qi(-s.Rational(5,8),U,V,x,z)-(8*V**2-5*U**2+9*(x+15*z)**2))==0
assert s.expand(qi(-4,U,V,x,z)-(V**2-4*U**2-9*(x-3*z)**2))==0
assert s.expand(qi(-1,U,V,x,z)-(V**2-U**2+36*z*(x+6*z)))==0
assert {i*i%5 for i in range(5)}=={0,1,4}
def det(U,V):
 f=s.fraction(s.cancel(U**2+3*(x*x-2*x+33)))[0]
 a=9*(x*x+15)-(x+1)*U;b=2*(x-5)*V-(x+1)*U
 A,B=[s.Poly(s.rem(F,f,x),x) for F in (a,b)]
 return red(A.nth(0)*B.nth(1)-A.nth(1)*B.nth(0))
w=4*u**3+4*u**2*v+6*u*v+9*u-36*v
assert red(det(u*(x-3),v*(x-3))+216*w/(u*u+3))==0
G=4*u**4+16*u**3-87*u**2-144*u+432
assert red(s.resultant(w,v*v-4*u*u-9,v)+(4*u*u+9)*3*G)==0
print('cone cross determinant:',w,'=>',G)
A=k**4+648*k**2+2304*k-66096
B=k**4+648*k**2-6912*k-314928
for sign,target,c in [(-1,A,9),(1,B,3)]:
 U=sign*(k+36*(x+6)/k)/2;V=(k-36*(x+6)/k)/2
 assert red(det(U,V)+c*(k*k+204)*target/(8*k*(k*k+108)))==0
 print('smooth ruling:',target)
for P,a,p in ((G,u,5),(A,k,11),(B,k,5)):
 assert int(s.Poly(P,a).LC())%p!=0
 assert not any(int(P.subs(a,j))%p==0 for j in range(p))
 print('no projective Fp root at p=',p)
print('PASS all identities')
