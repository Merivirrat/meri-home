import sympy as S
I=S.I;m,u,V,j,z,x=S.symbols("m u V j z x")
A=2*u*(1+u*u);j0=A*A;B=2*(3*u*u+1)*V
reduce=lambda g:S.rem(S.expand(g),V*V+3*u*u+4,V)
assert reduce(B*B+16+27*j0)==0
zs=[4*u*u*(1+u*u),A*(-u-V),A*(-u+V)]
assert reduce(S.prod(z-q for q in zs)-(z**3+4*j0*z-4*j0*j0))==0
uu=-4*I*m/(m*m+3);vv=2*I+m*uu
assert S.cancel(vv*vv+3*uu*uu+4)==0
K=S.QQ_I
mod=lambda a:S.expand(a)
jseed=S.simplify(j0.subs(u,uu).subs(m,1+I));useed=S.simplify(uu.subs(m,1+I));vseed=S.simplify(vv.subs(m,1+I))
print("u,V,j",useed,vseed,jseed)
print("z_i",[S.simplify(q.subs({u:useed,V:vseed})) for q in zs])
def point(p,iv,sqrtm6=None):
 mm=(1+iv)%p
 inv=lambda v:pow(v%p,-1,p)
 u=-4*iv*mm*inv(mm*mm+3)%p
 V=(2*iv+mm*u)%p
 A=2*u*(1+u*u)%p;j=A*A%p
 z=[4*u*u*(1+u*u)%p,A*(-u-V)%p,A*(-u+V)%p]
 assert (V*V+3*u*u+4)%p==0
 print("p",p,"i",iv,"den",(mm*mm+3)%p,"u",u,"V",V,"j",j,"z",z)
 if sqrtm6 is None:
  signs=[int(pow(q,(p-1)//2,p)) for q in z]; print("Legendre",[-1 if s==p-1 else s for s in signs]);return signs
 h=sqrtm6*A%p;t=(9*h*h-32)%p
 co=[-t**3*(4+3*h),6*t**3,3*t*t*(28-9*h),-4*t*t,3*t*(28+9*h),6*t,3*h-4]
 co=[v%p for v in co]
 F=S.Poly(sum(co[i]*x**i for i in range(7)),x,modulus=p);assert F.degree()==6 and S.gcd(F,F.diff()).degree()==0
 count=sum(1 if (q:=int(F.eval(k))%p)==0 else 2 if pow(q,(p-1)//2,p)==1 else 0 for k in range(p))
 count+=2 if pow(co[-1],(p-1)//2,p)==1 else 0
 assert (p+1-count)%2==0
 a=(p+1-count)//2;print("A,h",A,h,"coeff",co,"points",count,"a",a,"disc",a*a-4*p)
 assert a%p
 return a
s1=point(29,12);s2=point(29,17);assert s1!=s2 and all(v!=0 for v in s1+s2)
a1=point(149,44,21);a2=point(149,105,21);assert (a1,a2)==(14,-8)
