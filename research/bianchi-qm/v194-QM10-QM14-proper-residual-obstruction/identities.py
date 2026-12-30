import sympy as S
u,s,z = S.symbols('u s z')
A=-19*s*s+18*s-11
B=4*s**4+4*s**3+s*s-2*s+1
r=(-2*u-5)/(2*u-7)
assert S.cancel(A.subs(s,r)*(2*u-7)**2-64*(-3*u*u-6))==0
assert S.cancel(B.subs(s,r)*(2*u-7)**4-4*(16*u**4-32*u**3+1032*u*u+1576*u+1549))==0
print('D82 corrected-model identities verified')
Z=1/(1+s*s)
t=(Z+1)**2*(Z-1)/(4*Z)
j=s*(s*s+2)/(2*(s*s+1))
assert S.cancel(t+j*j)==0
D=(Z-1)*(Z*Z+3*Z+4)/Z
assert S.cancel(D/s**2-(-4*s**4-11*s*s-8)/(1+s*s)**2)==0
print('D14 j and discriminant identities verified')
