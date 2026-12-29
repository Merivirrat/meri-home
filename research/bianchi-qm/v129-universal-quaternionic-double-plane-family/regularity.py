"""Rational nonempty witnesses for the universal and d=5,7 branch strata."""
import sympy as s,itertools
x,y,z,u,v,t=s.symbols("x y z u v t")
C=y*z-x*x
D=x*x+y*y+z*z
L=[(1,2,3),(2,3,5)]
mat=lambda F:s.hessian(F,(x,y,z))/2
def evalq(F,P):
    return s.expand(F.subs(dict(zip((x,y,z),P)),simultaneous=True))
def cross(a,b):return tuple(s.Matrix(a).cross(s.Matrix(b)))
def disc_line(F,l):
    M=mat(F);assert M.det()!=0
    return (s.Matrix(l).T*M.adjugate()*s.Matrix(l))[0]
# Universal family: all 13 crossings transverse and no triple.
quartic=evalq(D,(u*v,u*u,v*v));assert quartic==u**4+u*u*v*v+v**4
disc=s.discriminant(quartic.subs(v,1),u);assert disc and quartic.subs({u:1,v:0})!=0
td=[disc_line(F,l)for F in (C,D)for l in L];assert all(td)
rr=[s.resultant(quartic.subs(v,1),(l[0]*u+l[1]*u*u+l[2]),u)for l in L];assert all(rr)
vals=[evalq(F,cross(*L))for F in (C,D)];assert all(vals)
print('universal conics determinants',mat(C).det(),mat(D).det())
print('quartic restriction',quartic,'discriminant',disc)
print('line tangency tests',td,'resultants excluding common conic intersections',rr,'line-pair point evaluations',vals)
# d5: C plus smooth cubic with order5 contact, plus one transversal line.
F=x*y*y+C*z
assert evalq(F,(u*v,u*u,v*v))==u**5*v
# Smooth cubic: three partials have no common projective zero.
def smooth_cubic(F):
    grads=[s.diff(F,q)for q in (x,y,z)]
    for i,q in enumerate((x,y,z)):
        vs=(x,y,z)[i+1:];sub={r:0 for r in (x,y,z)[:i]};sub[q]=1
        g=[f.subs(sub)for f in grads]
        if vs:assert list(s.groebner(g,*vs,domain=s.QQ))==[1]
        else:assert any(g)
smooth_cubic(F)
line=(1,1,1)
LC=evalq(C,(x,y,-x-y));LF=evalq(F,(x,y,-x-y))
assert LC.subs({x:1,y:0}) and LF.subs({x:1,y:0})
dd=s.discriminant(LC.subs(y,1),x),s.discriminant(LF.subs(y,1),x)
assert all(dd);assert all(sum(a*b for a,b in zip(line,P))for P in ((0,0,1),(0,1,0)))
assert s.resultant(LC.subs(y,1),LF.subs(y,1),x)
print('d5 smooth cubic',F,'restriction',evalq(F,(u*v,u*u,v*v)),'line discriminants',dd)
# d7: two smooth Weierstrass cubics meeting order7 at flex infinity.
E=y*y*z-x**3+x*z*z-z**3
G=E+x*z*z
smooth_cubic(E);smooth_cubic(G)
assert s.expand(G-E)==x*z*z
assert E.subs(z,0)==-x**3
assert s.expand(E.subs(x,0)-z*(y-z)*(y+z))==0
print('d7 cubics',E,G,'difference',s.expand(G-E),'restricted linear divisor x=0:',s.factor(E.subs(x,0)))
print('all rational regularity controls PASS')
