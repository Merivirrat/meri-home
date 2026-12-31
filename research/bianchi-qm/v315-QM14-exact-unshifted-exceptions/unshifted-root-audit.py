import sympy as S
z,d,p0,q0,r0,h=S.symbols('z d p0 q0 r0 h')
def red(f): return S.Poly(S.expand(f),d).rem(S.Poly(d*d+7,d)).as_expr()
A=red((z-r0-2*d)*(z*z+(p0+d)*z+q0+h*d)**2)
I=S.Poly(A.coeff(d),z)
print('imag coefficients:',[(i,S.factor(I.nth(i))) for i in [3,2,0]])
assert S.expand(I.nth(3)+2*(-h+p0+r0))==0
sol1=S.solve(I.nth(3),p0)[0]; assert S.simplify(sol1-(h-r0))==0
# fixed note uses h=p0+r0
B=S.factor(I.nth(2).subs(p0,sol1));print('z2 reduced',B)
assert S.simplify(S.solve(B,q0)[0]-(7-r0*h))==0
assert S.expand(I.nth(0).subs(q0,7-r0*h)-14*(h*h+r0*h-7))==0
P=625*h**7-875*h**6+4725*h**5-6615*h**4+8771*h**3-2961*h*h+6615*h-9261
assert all(int(P.subs(h,i))%11 for i in range(11))
print('septic mod11 no rational root')
