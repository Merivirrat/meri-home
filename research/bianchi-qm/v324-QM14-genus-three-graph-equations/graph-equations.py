"""Certified genus-three graph resolvents. Python stdlib and PARI/GP only.
GP only supplies guesses; polynomial root isolation and final integer coefficient
rounding are independently certified by exact integer inequalities below."""
from itertools import permutations,combinations
from math import comb,factorial
from pathlib import Path
from collections import defaultdict
import subprocess,os,sys,json,hashlib
Q=1<<2048
GP=os.environ.get("GP","tools-pari/installed/usr/bin/gp")
NMAX=31
code=r"""default(realbitprecision,3400);
f=(x+8)^2*(x^3+24*x^2+692*x-5488);
for(h=1,31,b=100000*(1-70*h+392*h^2); c=2500000000*(1+28*h)^2; v=polroots(f^2-b*x*f+c*x^2); for(i=1,#v,print(h," ",round(real(v[i])*2^2048)," ",round(imag(v[i])*2^2048))))
"""
data=subprocess.run([GP,"-fq"],input=code,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
assert not data.stderr,data.stderr
roots=defaultdict(list)
for l in data.stdout.splitlines():
    h,a,b=map(int,l.split()); roots[h].append((a,b))
def prod(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def ev(co,z):
    r,i=co[-1],0; q=1
    for c in reversed(co[:-1]):
        r,i=prod((r,i),z); q*=Q; r+=c*q
    return r,i
def conv(x,y):
    z=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):z[i+j]+=a*b
    return z
f=conv([64,16,1],[-5488,692,24,1])
assert f==[-351232,-43520,7120,1140,40,1]
perms=[(p,sum(p[i]>p[j] for i,j in combinations(range(5),2))%2) for p in permutations(range(5))]
def rnd(a):return (a+Q//2)//Q
def multq(z,w):return tuple(rnd(k) for k in prod(z,w))
def spec(h,rr):
    b=100000*(1-70*h+392*h*h);c=2500000000*(1+28*h)**2
    co=conv(f,f)
    for j,v in enumerate(f):co[j+1]-=b*v
    co[2]+=c;R=2+max((abs(u)+abs(v))//Q for u,v in rr)
    M=(1<<10)*sum(abs(a)*R**j for j,a in enumerate(co))
    assert len(rr)==10 and all(max(abs(a-c),abs(b-d))>8 for (a,b),(c,d) in combinations(rr,2))
    for z in rr:         # isolated open discs radius 4/Q by Rouche
        n0=ev(co,z); n1=ev([i*co[i] for i in range(1,11)],z)
        assert sum(map(abs,n0))+16*M*Q**8<4*max(map(abs,n1))
        assert max(map(abs,z))>2*(Q>>100)
    # On every isolating disk |z|>2^-100, |z|<R.
    derivbound=abs(f[0])*(1<<200)+sum(abs(k-1)*abs(v)*R**max(k-2,0) for k,v in enumerate(f) if k>=1)
    assert 8*derivbound<Q
    br=[[],[]]
    for z in rr:
        ga=ev(f,z); u,v=z; d=(u*u+v*v)*Q**4
        num=2*(ga[0]*u+ga[1]*v)-b*d
        assert abs(num)>d # appropriate real sign of 2 f(z)/z-b
        br[int(num>0)].append(z)
    for ar in br:
        ar.sort(key=lambda z:(int(z[1]!=0),z[0] if z[1]==0 else z[1]))
        assert len(ar)==5 and all(z[1]==0 for z in ar[:3]) and ar[3][1]<0 and ar[4]==(ar[3][0],-ar[3][1])
    # Increasing three real roots followed by lower/upper conjugates =>
    # each Vandermonde is positive imaginary. Their product is negative while
    # omega+ omega- is positive for h=1,...,31. Thus raw permutation sign reverses.
    RR=[[multq(u,v) for v in br[1]] for u in br[0]]
    val=[[],[]]
    for p,sg in perms:
        val[sg].append((sum(RR[i][p[i]][0] for i in range(5)),sum(RR[i][p[i]][1] for i in range(5))))
    # l^1 coefficient error at step 60, allowing rounding after every product.
    # Each rounded root pairing differs by <=(40R+10)/Q.
    delta=40*R+10; L=5*R*R
    assert 4*60*(delta+122)*(L+3)**59<Q
    both=[]
    for vv in val[::-1]: # output + relative parity, then -
        a=[(Q,0)]
        for w in vv:
            s=[(0,0)]+a.copy()
            for k,z in enumerate(a):
                u,v=multq(z,w);s[k]=(s[k][0]-u,s[k][1]-v)
            a=s
        assert all(abs(i)*4<Q and abs(r-rnd(r)*Q)*4<Q for r,i in a)
        both.append([rnd(r) for r,i in reversed(a)])
    return both
samples=[spec(h,roots[h]) for h in range(1,32)]
def interpolate(v,degree):
    out=[0]*(degree+1); basis=[1]
    for j in range(len(v)):
        if j>degree:assert v[0]==0
        else:
            coeff,rem=divmod(v[0],factorial(j));assert rem==0
            for k,c in enumerate(basis):out[k]+=coeff*c
            basis=conv(basis,[-j-1,1])
        v=[b-a for a,b in zip(v,v[1:])]
    return out
polys=[[interpolate([s[eps][n] for s in samples],n//2) for n in range(61)] for eps in range(2)]
s=json.dumps(polys,separators=(",",":"),ensure_ascii=True)
print("EQUATIONS primitive monic degree 60, h=1/(nu+4), coefficients highest S-power first; integer vectors ascending in h.")
for i,p in enumerate(polys):
    print("relative parity",("+" if i==0 else "-"),"coefficient height bits",max(abs(v).bit_length() for row in p for v in row),"coefficient rows 0,1,2",p[:3])
assert polys[0]!=polys[1] and all(polys[0][i]==polys[1][i] for i in range(10))
print("JSON bytes",len(s),"sha256",hashlib.sha256(s.encode()).hexdigest())
if len(sys.argv)>1:Path(sys.argv[1]).write_text(s)
print("PASS")
