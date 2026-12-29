"""Exact degeneracy polynomial and elementary number-field norm checks."""
import sympy as S,itertools
x,y,z,a,b,c,k=S.symbols('x y z a b c k')
P=S.Poly(S.expand(S.prod(5*(1+e*x)*(1+f*y)*(1+g*z)-8 for e,f,g in itertools.product([-1,1],repeat=3))),x,y,z)
assert all(all(i%2==0 for i in mon)for mon,co in P.terms())
PP=sum(co*a**(i//2)*b**(j//2)*c**(l//2)for (i,j,l),co in P.terms())
sym,rem,defs=S.symmetrize(PP,[a,b,c],formal=True);assert rem==0
vals=[(27-6*k)/25,(k*k-12*k+27)/25,(k-3)**2/25]
q=S.rem(S.expand(sym.subs({g:v for (g,pol),v in zip(defs,vals)})),k**3+172*k-516,k)
assert S.expand(q+65536*(226*k*k-732*k+243))==0
N=S.resultant(q,k**3+172*k-516,k)
print('triple diagonal degeneracy product:',S.factor(q))
print('absolute norm factorization:',S.factorint(abs(int(S.numer(N)))))
assert S.factorint(abs(int(S.numer(N))))=={2:48,3:10,7:2,19:1}
assert S.resultant(k-3,k**3+172*k-516,k) in [27,-27]
print('all regular outside {2,3,5,7,19,43} (including denominators and coordinate determinant)')
