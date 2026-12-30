import sympy as S
r,j,z,v,X,U,W=S.symbols('r j z v X U W')
P=r**4-4*r**3+16*(1-j)
assert S.expand(S.discriminant(P,r)+2**16*(j-1)**2*(16*j+11))==0
assert S.expand(P.subs(r,z+1)-(z**4-6*z*z-8*z+13-16*j))==0
assert S.factor(S.discriminant(v**3-3*v*v+(4*j-1)*v-1,v))==-16*(j-1)**2*(16*j+11)
jj=(-v**3+3*v*v+v+1)/(4*v)
assert S.cancel(-11-16*jj-(v-4)*(2*v+1)**2/v)==0
assert S.expand(64*(X**3+X*X+3*X-1).subs(X,(1-U*U)/4)-(-U**6+7*U**4-59*U*U-11))==0
assert S.expand(-11-16*(1+(r**4-4*r**3)/16)+(r*r+2*r+3)*(r-3)**2)==0
f=-(r*r+2*r+3)*(r**4-4*r**3+16)
assert S.cancel(f.subs(r,2+176/X)*X**6/176**2-(X**5+96*X**4-28*176*X**3-35*176**2*X*X-10*176**3*X-176**4))==0
g=X**4-8*X**3+66*X*X-48*X-11
assert S.expand((1-U*U)*(-U**6+7*U**4-59*U*U-11)-g.subs(X,U*U))==0
a,b,c,d,e=S.Poly(g,X).all_coeffs();I=12*a*e-3*b*d+c*c;J=72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3
assert (I,J)==(3072,-442368)
print("All D22 polynomial identities verified; Prym I,J",I,J)
