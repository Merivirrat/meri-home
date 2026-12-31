import json
import numpy as np
from pathlib import Path
R=[tuple(map(int,l.split())) for l in Path('primes.txt').read_text().splitlines()]
def cubic_for(p,a,t):
    # Norm(U-(alpha-t)^2) for f(alpha)=alpha^3-alpha^2+(2a-1)alpha+a+3.
    # companion matrix over Fp; compute trace, trace(A^2), determinant of (alpha-t)^2.
    X=np.array([[0,0,-a-3],[1,0,1-2*a],[0,1,1]],dtype=np.int64)%p
    if t is None:return [a+3,2*a-1,-1,1]
    X=(X-t*np.eye(3,dtype=np.int64))%p
    Z=(X@X)%p
    tr=int(np.trace(Z))%p
    tr2=int(np.trace(Z@Z))%p
    b=(tr*tr-tr2)*pow(2,-1,p)%p
    det=sum(((-1)**inv)*int(Z[0,i])*int(Z[1,j])*int(Z[2,k]) for i,j,k,inv in [(0,1,2,0),(0,2,1,1),(1,0,2,1),(1,2,0,0),(2,0,1,0),(2,1,0,1)])
    return [-det%p,b,-tr%p,1]
def evalp(f,x,p):
    y=0
    for c in f[::-1]: y=(y*x+c)%p
    return y
def disc(f,p):
    d,c,b,a=f
    return (b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d)%p
def ap(f,p):
    return -sum(0 if (z:=evalp(f,x,p))==0 else 1 if pow(z,(p-1)//2,p)==1 else -1 for x in range(p))
D=[]
for p,a,tr in R:
    f0=cubic_for(p,a,None)
    if not disc(f0,p):continue
    A=[]
    for t in [None,*range(p)]:
        f=cubic_for(p,a,t)
        if disc(f,p) and ap(f,p)**2==tr**2: A.append(p if t is None else t)
    D.append((p,a,tr,A))
    print(p,a,tr,len(A),A)
Path("allowed.txt").write_text("\n".join(f"{p} {a} {tr} {len(A)} "+" ".join(map(str,A)) for p,a,tr,A in D)+"\n")
