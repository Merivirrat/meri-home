"""Exact genus-three point counts vs three elliptic quotient twists.

For the v36 QM6 parameter over Q(sqrt(-19)); check all degree-one good
rational residue characteristics p<=400 for both embeddings.
"""
import csv,sys,collections,sympy as s
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow(['p','w','j','C_points','trace_C','resolvent_roots','trace_WeilRes','status'])
def chi(x,p):
    x%=p
    if not x:return 0
    return 1 if pow(x,(p-1)//2,p)==1 else -1
def norm_poly(b,c,d,j,p):
    # -Norm(r), using r=b*x+c*x²+d*(x³+3j/2) in R.
    return (j*(16*b**4+48*b**3*d*j-32*b*b*d*d*j-32*b*c**3*j+64*b*c*c*d*j+72*b*c*d*d*j*j-32*b*d**3*j*j-16*c**4*j-96*c**3*d*j*j+120*c*c*d*d*j*j-64*c*d**3*j*j+3*d**4*j**3+16*d**4*j*j)*pow(16,-1,p))%p
def cnorm(u,v,j,p):
    b=(4*u*u+3*j*v*v)%p
    c=4*u*(3*u-2*v)%p
    d=4*v*(3*u-2*v)%p
    return norm_poly(b,c,d,j,p)
def e_trace(z,p):
    return -sum(chi(x*(x*x+2*z*x-3*z*z),p)for x in range(p))
c=collections.Counter()
for p in s.primerange(5,401):
    if p==43:continue
    rs=[r for r in range(p)if (r*r+19)%p==0]
    for r in rs:
        j=((-787+168*r)*pow(1849,-1,p))%p
        if not j or (27*j+16)%p==0:continue
        # q conic with distinguished point b=1,c=d=0, param all P1:
        S=sum(chi(cnorm(u,1,j,p),p)for u in range(p))+chi(cnorm(1,0,j,p),p)
        points=p+1+S
        zz=[z for z in range(p)if (z**3+4*j*z-4*j*j)%p==0]
        # Resolvent cubic discriminant square here, so roots=0 or 3; each degree-one orbit gives trace.
        if len(zz) not in (0,3):raise ValueError((p,r,j,zz))
        tr=sum(e_trace(z,p)for z in zz)
        assert -S==tr,(p,r,j,points,-S,tr,zz)
        c['split_cubic' if zz else 'inert_cubic']+=1;c['verified']+=1
        w.writerow([p,r,j,points,-S,len(zz),tr,'pass'])
print(dict(c),file=sys.stderr)
