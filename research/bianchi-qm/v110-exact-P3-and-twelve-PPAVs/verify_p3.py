"""Exact characteristic-zero certificate of the recovered P3 group."""
import sympy as S,json,pathlib,math
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'p3_reconstructed.json').read_text())
r,w,z=S.symbols('r w z')
def poly(cs):return sum((S.Rational(a)+S.Rational(b)*w)*r**i for i,(a,b)in enumerate(cs))
R=poly(D['R_ascending']);B=poly(D['u1_ascending']);C=poly(D['c_ascending'])
K=S.QQ.algebraic_field(S.sqrt(-19))
Rf=S.Poly(R.subs(w,S.sqrt(-19)),r,domain=K)
print('R irreducible over K',Rf.is_irreducible,flush=True)
assert Rf.is_irreducible
G=S.groebner([R,w*w+19],r,w,domain=S.QQ,order='lex')
def red(x):return G.reduce(S.expand(x))[1]
basis=[r**i*w**j for i in range(4)for j in range(2)]
def vec(x):
 p=S.Poly(red(x),r,w)
 return S.Matrix([p.coeff_monomial(m)for m in basis])
def inv(x):
 mat=S.Matrix.hstack(*(vec(x*m)for m in basis))
 s=mat.inv()*vec(1)
 return red(sum(a*b for a,b in zip(s,basis)))
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
f=sum(2*(a+b*w)*z**(6-i)for i,(a,b)in enumerate(pairs)) # x=1/z
u=z*z+B*z+r
g=S.Poly(S.expand(f-C*u**3),z)
gcoeff=[red(g.nth(i))for i in range(7)]
D0=gcoeff[6];assert D0!=0 and red(C)!=0
Dinv=inv(D0)
k2=red(gcoeff[5]*Dinv/2)
k1=red((gcoeff[4]*Dinv-k2*k2)/2)
k0=red((gcoeff[3]*Dinv-2*k2*k1)/2)
h=z**3+k2*z*z+k1*z+k0
certificate=S.Poly(S.expand(f-C*u**3-D0*h*h),z)
assert all(red(t)==0 for t in certificate.all_coeffs())
# h has nonzero resultant with u: at mod73 every chart point is disjoint
# from branch points. Verify exact in relative quotient by reducing h mod u.
# Compute resultant of monic u and normalized cubic via polynomial remainder.
h1=red(k1 - r + B*B - k2*B)
h0=red(k0+B*r-k2*r)
result=red(h0*h0 - B*h0*h1+r*h1*h1)
assert result!=0 and red(result*inv(result))==1
assert red(B*B-4*r)!=0 # distinct support
print('exact f = C u^3 + D0 h_monic^2 in degree8 field; C,D0,resultant,discriminant nonzero',flush=True)
out={'D0':str(D0),'h_monic_ascending':[str(k0),str(k1),str(k2),'1']}
(here/'p3_square_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
# Check absolute norm polynomial discriminant (generator r not integral).
P=S.Poly(S.resultant(R,w*w+19,w),r,domain=S.QQ).monic()
assert P.degree()==8 and P.is_irreducible
print('absolute r norm polynomial degree',P.degree(),flush=True)
