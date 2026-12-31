"""Independent finite odd-unit disks in the unramified quadratic 2-adic ring."""
from collections import Counter
N=18; M=2**N
r=next(t for t in range(1,M,2) if pow(t,3,M)==3)
def add(a,b):return ((a[0]+b[0])%M,(a[1]+b[1])%M)
def neg(a):return(-a[0]%M,-a[1]%M)
def sub(a,b):return add(a,neg(b))
def mul(a,b):return ((a[0]*b[0]-a[1]*b[1])%M,(a[0]*b[1]+a[1]*b[0]-a[1]*b[1])%M)
def scale(a,c):return (a[0]*c%M,a[1]*c%M)
def pw(a,n):
 q=(1,0)
 for _ in range(n):q=mul(q,a)
 return q
def val(n):return (n&-n).bit_length()-1 if n else N
def vp(a):return min(val(a[0]),val(a[1]))
bi=[-3,-3297,-101563,-(4*1649**2+0)] # derive b2,b4,b6,b8 below
a1,a2,a3,a4,a6=1,-1,1,-1649,-25391
b4=2*a4+a1*a3;b6=4*a6+a3*a3;b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
H=(0,r);h31=31*pow(3,-1,M)%M
disks=[]
def visit(z,n):
 hz=scale(H,z);D=pw(sub(hz,(1,0)),2);nx=sub(scale(hz,h31),scale(D,20))
 f=-243*z**6+286*z**3-27
 a=add(add(pw(nx,4),scale(mul(pw(nx,2),pw(D,2)),-b4)),add(scale(mul(nx,pw(D,3)),-2*b6),scale(pw(D,4),-b8)))
 b=scale(D,h31*h31*f)
 vf=val(f);vab=vp(sub(a,b));vb=vp(b)
 if (vf<n and vf%2) or (vf+3<=n and (f//2**vf)%8!=1):disks.append((z,n,'empty'));return
 if vab<n and vab<=vb:disks.append((z,n,'smooth double'));return
 assert n<N
 visit(z,n+1);visit(z+2**n,n+1)
visit(1,1)
print('r mod 2^18',r,'coverage',sum(2**(N-n) for z,n,k in disks),'of',2**(N-1),'max precision',max(n for z,n,k in disks),'leaves',Counter(k for *_,k in disks))
print(sorted(disks,key=lambda t:(t[1],t[0])))
assert len(disks)==16 and sum(2**(N-n) for z,n,k in disks)==2**(N-1)
