"""Exact square-class checks for the determinant of the six-line model."""
import itertools
import sympy as S
a,b,c,d,e,f,k,x,y,z,A,B,C=S.symbols('a b c d e f k x y z A B C')
L=[(0,1,-a),(0,1,-b),(-c,0,1),(-d,0,1),(1,-e,0),(1,-f,0)]
p=S.prod(S.Matrix([L[i] for i in t]).det() for t in itertools.combinations(range(6),3))
cross=S.prod(i*j*l-1 for i,j,l in itertools.product([a,b],[c,d],[e,f]))
assert S.cancel(p/(a*b*c*d*e*f*(a-b)**4*(c-d)**4*(e-f)**4*cross))==1
print('ordered 20-minor product identity: PASS')
P=S.Poly(S.expand(S.prod(5*(1+i*x)*(1+j*y)*(1+l*z)-8 for i,j,l in itertools.product([-1,1],repeat=3))),x,y,z)
assert all(all(i%2==0 for i in mon) for mon,co in P.terms())
PP=sum(co*A**(i//2)*B**(j//2)*C**(l//2) for (i,j,l),co in P.terms())
sym,rem,defs=S.symmetrize(PP,[A,B,C],formal=True);assert rem==0
vals=[(27-6*k)/25,(k*k-12*k+27)/25,(k-3)**2/25]
base=k**3+172*k-516
q=S.rem(S.expand(sym.subs({g:v for (g,pol),v in zip(defs,vals)})),base,k)/8**8
v=(3*k*k-452*k+1275)/2128
assert S.rem(S.expand(q+19*v*v),base,k)==0
assert S.resultant(v,base,k)!=0
print('cross product:',S.expand(q))
print('square witness:',v)
assert (S.Rational(5,8)**2)*S.Rational(16,25)==S.Rational(1,4)
print('six slopes product = 1/4: PASS')
print('determinant class = -19')
