import sympy as S,json,pathlib
here=pathlib.Path(__file__).resolve().parent
b,z,l,x=S.symbols('b z l x')
F=b**3+172*b-516
Z=z**4+(-4*b*b/9-4*b/3-S.Rational(742,9))*z*z+(40*b*b/27+40*b/9+S.Rational(7240,27))*z-4*b*b/9-4*b/3-S.Rational(715,9)
G=S.groebner([Z,F],z,b,domain=S.QQ,order='lex')
def red(t):return G.reduce(S.expand(t))[1]
basis=[z**i*b**j for i in range(4)for j in range(3)]
def vec(t):
 p=S.Poly(red(t),z,b);return S.Matrix([p.coeff_monomial(m)for m in basis])
def inv(t):
 M=S.Matrix.hstack(*(vec(t*m)for m in basis));v=M.inv()*vec(1);return red(sum(c*m for c,m in zip(v,basis)))
A=2*b*b+10*b-75
E=red(6+2814*inv(A))
print('E',E,flush=True)
C=x**3-(z*z+3)*x*x+(z**4+E*z*z+3)*x-(z*z-1)**2
cand=json.loads(((here.parent/'v111-numerical-inverse-period' if (here.parent/'v111-numerical-inverse-period').exists() else here.parent/'bianchi-v111')/'candidate_exact_equations.json').read_text())
old=S.sympify(cand['l_equation'],locals={'b':b,'z':z,'l':l})
# relation old(-48*l removed) = -48*A * compact cubic multiplied by (z+1)^-2
cc=S.Poly(S.expand(old*(z+1)**2+48*A*C.subs(x,l*(z+1)**2)),l)
assert all(red(a)==0 for a in cc.all_coeffs())
print('compact cubic',C,flush=True)
dis=red(S.discriminant(C,x));print('disc',S.factor(dis),flush=True)
# exact regularity check: C discriminant nonzero on full field
assert dis!=0 and red(dis*inv(dis))==1
out={'b':str(F),'z':str(Z),'cubic_x':str(C),'disc':str(dis)}
(here/'compact_candidate.json').write_text(json.dumps(out,indent=2)+'\n')
