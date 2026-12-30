import sympy as S
z,s,B,C,D,E,a,b,d=S.symbols("z s B C D E a b d")
f=-16*s**3-59*s**2-82*s-19
g=256*(s+d)**3-128*a*(s+d)**2+144*b*(s+d)-27*b*b/a+16*a*a*(s+d)-4*a*b
eq=S.Poly(S.expand(g+16*f),s).all_coeffs()
dd=S.solve(eq[0],d)[0]; bb=S.solve(eq[1].subs(d,dd),b)[0]
last=S.factor(eq[2].subs({d:dd,b:bb}));print(dd,bb,last)
p1=z**4+10*z*z+8*z-3-16*s
p2=z**4+3*z*z+64*z+S.Rational(537,4)+108*s
assert S.expand(S.discriminant(p1,z)-2**16*f)==0
assert S.expand(S.discriminant(p2,z)+2**10*3**9*f)==0
ss=(z**4+10*z*z+8*z-3)/16
F6=z**6+20*z**4+20*z**3+125*z*z+180*z+358
assert S.cancel(f.subs(s,ss)+(z**3+5*z+2)**2*F6/256)==0
v=S.symbols("v")
assert S.expand(S.discriminant(v**3+5*v*v+(7+4*s)*v-1,v)-16*f)==0
print("identities passed")
