import sympy as S,itertools as it
a,x,y,z=S.symbols('a x y z')
def vec(*v):return S.Matrix(v)
lines=[vec(1,0,0),vec(0,1,0),vec(0,0,1),vec(a,1,x),vec(1,z/a,1),vec(y,1,1)]
# Last line tangent, restriction (U,V,-y U-V).
U,V=S.symbols('U V')
P=vec(U,V,-y*U-V)
def cr(l,m):return l.cross(m).applyfunc(S.factor)
def dot(l,m):return S.factor(l.dot(m))
def disc(cyc):
 ps=[cr(lines[i],lines[j]) for i,j in zip(cyc,cyc[1:]+cyc[:1])]
 # conic through first four, pencil of two reducible conics
 q1=(cr(ps[0],ps[1]),cr(ps[2],ps[3]));q2=(cr(ps[0],ps[2]),cr(ps[1],ps[3]))
 c1=dot(q2[0],ps[4])*dot(q2[1],ps[4]);c2=dot(q1[0],ps[4])*dot(q1[1],ps[4])
 f=S.Poly(S.expand(c1*dot(q1[0],P)*dot(q1[1],P)-c2*dot(q2[0],P)*dot(q2[1],P)),U,V)
 co=[S.factor(f.coeff_monomial(m)) for m in (U*U,U*V,V*V)]
 gcd=S.gcd_list(co);co=[S.cancel(i/gcd) for i in co]
 return S.factor(co[1]**2-4*co[0]*co[2])
for tail in it.permutations(range(1,5)):
 if tail[0]>tail[-1]:continue
 cyc=(0,)+tail
 print(''.join(str(i+1) for i in cyc),disc(cyc),flush=True)
