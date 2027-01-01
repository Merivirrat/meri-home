"""Direct Gaussian-integer CRT for the trace-fourth compact quartics, independent of degree-42 moments."""
from pathlib import Path
from itertools import permutations
from math import prod,factorial,gcd,isqrt
import ast, sympy as s
D=Path("bianchi-mod7-gaussian")
x,y=s.symbols("x y")
lines=(D/"line-data.gp").read_text().splitlines()
P=s.Poly(s.sympify(lines[0].split("=")[1].strip().rstrip(";").replace("^","**")),x)
cf=[(int(s.Poly(a,y).nth(0)),int(s.Poly(a,y).nth(1))) for a in reversed(P.all_coeffs())]
dr=s.Poly(s.sympify(lines[1].split("=")[1].strip().rstrip(";").replace("^","**")),y)
c=(int(dr.nth(0)),int(dr.nth(1)))
blocks={};group={}
for line in (D/"block-data.gp").read_text().splitlines():
    k,v=line.rstrip(";").split("=",1)
    if k=="blockvalue":
        t=s.Poly(s.sympify(v),y);target=int(t.nth(0)),int(t.nth(1))
    else:blocks[k]=ast.literal_eval(v)
for line in Path("bianchi-mod7-axis-quartic/axis-group-data.gp").read_text().splitlines():
    k,v=line.rstrip(";").split("=",1)
    if k in ("P56","T56"):group[k]=[list(map(int,row.split(","))) for row in v.strip("[]").split(";")]
    else:group[k]=ast.literal_eval(v)
P56,T56=group["P56"],group["T56"]
A,I=group["axisC"],group["axisI"]
B=1
while B**8<=sum((abs(a)+abs(b))*B**i for i,(a,b) in enumerate(cf[:8])):B*=2
cmax=max(abs(a) for mat in (P56,T56) for row in mat for a in row)
smallbound=210*cmax*16*B**5
bound=21*24*smallbound**4
print("root bound",B,"quartic coefficients bound bits",bound.bit_length())
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm(a):return a[0]**2+a[1]**2
def rem(a,b):
    n=norm(b);q=mul(a,(b[0],-b[1]));q=tuple((2*v+n)//(2*n) for v in q)
    bb=mul(q,b);return a[0]-bb[0],a[1]-bb[1]
def gcdg(a,b):
    while b!=(0,0):a,b=b,rem(a,b)
    return a
def ev(a,r,p):return (a[0]+r*a[1])%p
def rank(M,p):
    M=[[t%p for t in row] for row in M];k=0
    for j in range(len(M[0])):
        q=next((i for i in range(k,len(M)) if M[i][j]),None)
        if q is None:continue
        M[k],M[q]=M[q],M[k];a=pow(M[k][j],-1,p)
        M[k]=[(t*a)%p for t in M[k]]
        for i in range(k+1,len(M)):
            a=M[i][j]
            if a:M[i]=[(t-a*u)%p for t,u in zip(M[i],M[k])]
        k+=1
        if k==len(M):break
    return k
def choose(M,p):
    inds=[]
    for j in range(9):
        new=inds+[j]
        if rank([[row[k] for k in new] for row in M],p)==len(new):inds=new
        if len(inds)==3:return inds
    return None
def eval_data(row,sel=None):
    p,r,root=row
    assert s.isprime(p) and (r*r+1)%p==0 and len(set(root))==8
    assert all(sum(ev(a,r,p)*pow(z,i,p) for i,a in enumerate(cf))%p==0 for z in root)
    lab=[v for v in blocks["blockcosets"] if sum(prod(root[v[h-1]-1] for h in b) for b in blocks["blockdesign"])%p==ev(target,r,p)]
    if len(lab)!=1:return None
    bet=[root[k-1] for k in lab[0]]
    sq=prod(bet[j]-bet[i] for i in range(8) for j in range(i+1,8))*pow(ev(c,r,p),-1,p)%p
    assert (sq*sq+7)%p==0
    SM=[[0]*9 for _ in range(21)]
    for i in range(21):
        for j in range(9):
            z=0
            for k in range(8):
                u=v=k
                for h in range(j%3+1):u=A[i][u]-1;v=I[i][v]-1
                z+=pow(bet[k],j//3+2,p)*(bet[u]-bet[v])
            SM[i][j]=z%p
    mats=[]
    for sign in (-1,1):
        mat=[[sum((7*P56[i][k]-sign*sq*T56[i][k])*SM[k][j] for k in range(21))%p for j in range(9)] for i in range(21)]
        mats.append(mat)
    if sel is None:
        sel=[choose(M,p) for M in mats]
        if any(t is None for t in sel):return None
    values=[]
    for M,cols in zip(mats,sel):
        V=[[row[j] for j in cols] for row in M]
        assert rank(V,p)==3
        for a,b,d in mons:
            values.append((24//(factorial(a)*factorial(b)*factorial(d))*sum(pow(v[0],a,p)*pow(v[1],b,p)*pow(v[2],d,p) for v in V))%p)
    return sel,values
mons=[(a,b,4-a-b) for a in range(5) for b in range(5-a)]
rows=[ast.literal_eval(t) for t in (D/"quartic-primes.txt").read_text().splitlines() if t.startswith("[")]
M=(1,0);values=[(0,0)]*30;sel=None
for idx,row in enumerate(rows):
    p,r,_=row
    result=eval_data(row,sel)
    if result is None:continue
    sel,res=result
    pi=gcdg((p,0),(-r,1))
    assert norm(pi)==p and ev(pi,r,p)==0
    inv=pow(ev(M,r,p),-1,p);N=mul(M,pi)
    values=[rem(add(v,mul(M,((w-ev(v,r,p))*inv%p,0))),N) for v,w in zip(values,res)]
    M=N
    if norm(M)>4*bound**2:
        print("CRT",idx+1,"primes; modulus absolute bits",(norm(M).bit_length()+1)//2,"selected columns",sel)
        break
assert norm(M)>4*bound**2
assert all(norm(t)<=bound**2 for t in values)
# Remaining primes independently verify every reconstructed coefficient.
n=0
for row in rows[idx+1:]:
    p,r,_=row;res=eval_data(row,sel)
    if res is None:continue
    assert [ev(t,r,p) for t in values]==res[1]
    n+=1
assert n>=5
print("held-out split primes",n)
with (D/"direct-compact-data.gp").open("w") as out:
    out.write("mon="+str(mons).replace("(","[").replace(")","]")+";\n")
    for k in range(2):
        vals=values[k*15:k*15+15]
        gg=(0,0)
        for a in vals:gg=gcdg(gg,a)
        qv=[]
        for a in vals:
            q=mul(a,(gg[0],-gg[1]));nn=norm(gg)
            assert q[0]%nn==q[1]%nn==0
            qv.append((q[0]//nn,q[1]//nn))
        vals=qv
        print("orientation",k,"Gaussian content",gg,"coefficients",vals)
        out.write(f"co{k+1}=["+",".join(f"({a})+({b})*y" for a,b in vals)+"];\n")
        out.write(f"raw{k+1}=["+",".join(f"({a})+({b})*y" for a,b in values[k*15:k*15+15])+"];\n")
    out.write("selminus="+str([j+1 for j in sel[0]])+"; selplus="+str([j+1 for j in sel[1]])+";\n")
print("PASS source-only Gaussian compact quartics via direct CRT")
