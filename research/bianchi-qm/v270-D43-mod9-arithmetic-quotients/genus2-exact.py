from sympy import symbols, Poly, QQ, resultant, rem, invert, factor, primerange, Rational as Q
a,u,t=symbols('a u t')
ka=a*a-a+11
b=-18*a-84;c=-144*a-344;d=-279*a-291
R0=Poly(u**6+2*b*u**4+(b*b-4*d)*u**2-c*c,a).rem(Poly(ka,a)).as_expr()
P=Poly(resultant(R0,ka,a),u,domain=QQ).monic()
assert P.is_irreducible
print('pair algebra polynomial',P.as_expr())
# a=-constant/linear coefficient; exact embedding
A=Poly(-R0.coeff(a,0),u,domain=QQ)*invert(Poly(R0.coeff(a),u,domain=QQ),P)%P
def el(x):
    return Poly(x,u,domain=QQ)%P
def inv(x): return invert(x,P)
def mul(*xs):
    out=el(1)
    for x in xs: out=out*x%P
    return out
def div(x,y): return mul(x,inv(y))
U=el(u); one=el(1); S=mul(U,U)
B=-18*A-84*one; C=-144*A-344*one; D=-279*A-291*one
V=(S+B-div(C,U))*Q(1,2); W=(S+B+div(C,U))*Q(1,2)
assert V*W%P==D
assert mul(U,W-V)==C
ds=[(527*A-4029*one)*Q(1,4),76*A-Q(1431,4)*one,(17*A-60*one)*Q(1,4),(-5*A+9*one)*Q(1,4)]
# For root of x²+h x+k, D9 polynomial reduces to e+f*x. Norm=e²-h*e*f+k*f².
def norm_pair(h,k):
    e=ds[0]-mul(k,ds[2])+mul(h,k,ds[3])
    f=ds[1]-mul(h,ds[2])+mul(h*h-k,ds[3])
    return (mul(e,e)-mul(h,e,f)+mul(k,f,f))%P
N1=norm_pair(U,V); N2=norm_pair(-U,W)
assert mul(N1,N2)==-one
ratio=div(N1,N2)
alpha=S-4*W
beta=mul(ratio,2*S+4*(V+W))
gamma=mul(ratio,ratio,S-4*V)
assert (mul(beta,beta)+12*mul(alpha,gamma)).is_zero
R=div(gamma,alpha)
assert (R+3*mul(div(beta,6*alpha),div(beta,6*alpha))).is_zero
print('PASS beta²/(alpha gamma)=-12 and R=-3*(beta/(6alpha))²')
def mod_val(q,r,p):
    z=0
    for h in q.all_coeffs():
        num,den=map(int,h.as_numer_denom())
        z=(z*r+num*pow(den,-1,p))%p
    return z
noncube=None; no_zeta=None
for p0 in primerange(5,10000):
    p=int(p0)
    if int(P.discriminant())%p==0: continue
    roots=Poly(P.as_expr(),u,modulus=p).ground_roots()
    for root in roots:
        j=int(root)%p
        try: r=mod_val(R,j,p)
        except ValueError: continue
        if p%3==2 and no_zeta is None:
            no_zeta=(p,j); print('mu3 absent witness',no_zeta)
        if p%3==1 and r and pow(r,(p-1)//3,p)!=1 and noncube is None:
            noncube=(p,j,r,pow(r,(p-1)//3,p)); print('noncube witness',noncube)
    if noncube and no_zeta: break
assert noncube and no_zeta
print('PASS W(zeta3,cuberoot(R))/W is S3 of degree 6')
