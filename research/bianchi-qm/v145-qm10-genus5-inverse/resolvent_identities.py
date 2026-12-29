"""Exact branch/cover, rationality and V4-resolvent identities for QM10."""
import itertools,sympy as s
x,t,u,Z,B=s.symbols("x t u Z B")
f=t*(x-1)**2*(x*x-6*x+1)+32*x**3
assert s.factor(s.discriminant(f,x))==262144*t**2*(t-27)*(t-2)**2
# general normal form known unique triple zero, simple zero, double pole
k=-8*(B-1)**2;den=(x-1)**2*(x**2+(2*B-4*B**2)*x+B**2)
tau=k*x**3/den
assert s.factor(s.diff(tau,x))==8*x**2*(B-1)**2*(3*B+x)*(-3*B*x+B+x**2+x)/((x-1)**3*(-4*B**2*x+B**2+2*B*x+x**2)**2)
assert s.cancel(tau.subs(x,-3*B)-27+27*(B+1)*(25*B**2+6*B+1)/(3*B+1)**3)==0
# S3 cubic quotient coordinate known Hill-Lawson
ts=(u*u+3)**3/(u*u-1)**2
e1=8-32/ts
P=Z**3-14*Z**2+(8*e1-4)*Z-e1**2-8
rs=[2*(u**4+6*u**2+41)/(u*u+3)**2,
    2*(3*u**4-8*u**3+18*u*u-8*u+11)/(u*u+3)**2,
    2*(3*u**4+8*u**3+18*u*u+8*u+11)/(u*u+3)**2]
assert s.cancel(P-s.prod(Z-r for r in rs))==0
f1=u*u+1;f2=u*u+2*u+5;f3=u*u-2*u+5
classes=[f2*f3,2*f1*f3,2*f1*f2]
squares=[4*(u**4-10*u*u-7)/(u*u+3)**3,
         4*(u**4-2*u*u-16*u+1)/(u*u+3)**3,
         4*(u**4-2*u*u+16*u+1)/(u*u+3)**3]
for r,cl,a in zip(rs,classes,squares):
    assert s.cancel(e1**2-56+4*r-cl*a*a)==0
assert s.cancel((4-2*ts)*(u*u-1)**2+2*f1*f2*f3)==0
print("exact quartic branch and all V4 pair-squareclass identities PASS")
# D680 specialization
jt=s.Rational(2197,288);t0=8*jt
assert ts.subs(u,7)==t0
assert [s.factor((a).subs(u,7))for a in [-2*f1,-f2,-f3]]==[-100,-68,-40]
F0=s.Poly(f.subs(t,t0),x)
group,alt=s.polys.numberfields.galois_group(F0,x);assert group.order()==4 and alt
sqclasses=[170,10,17]
for cl,d in zip(classes,sqclasses):assert s.sqrt(s.cancel(cl.subs(u,7)/d)).is_Rational
print("D680 rational quartic group",group,"pair-sum fields sqrt",sqclasses)
# Show the two rational Mobius groups and collisions from different translations.
I=s.I
def mobius(rs):
 out=[]
 for perm in [(0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0)]:
    M=s.Matrix([[r,1,-rs[perm[i]]*r,-rs[perm[i]]]for i,r in enumerate(rs)]).applyfunc(s.simplify)
    v=M.nullspace()[0]
    out.append(s.factor((v[0]*u+v[1])/(v[2]*u+v[3]),extension=I))
 return [s.cancel(a)for a in out]
T1=mobius([I,-I,-1+2*I,-1-2*I]);T3=mobius([-1+2*I,-1-2*I,1+2*I,1-2*I])
print("T12",T1,"T23",T3)
D=-170
for i,a in enumerate(T1):
 for j,b in enumerate(T3):
    eq=s.cancel(a-b)
    if i==j==0:assert eq==0;continue
    assert eq!=0
    poly=s.Poly(eq.as_numer_denom()[0],u,domain=s.QQ)
    for fac,exp in s.factor_list(poly)[1]:
        if fac.degree()==2:
            disc=fac.discriminant()
            rt=s.sqrt(disc/D)
            assert not rt.is_Rational,(i,j,disc)
        elif fac.degree()>2:raise AssertionError(fac)
 print("collision row",i,"verified")
print("no nonrational K=Q(sqrt(-170)) collision; all u are Q-rational")
