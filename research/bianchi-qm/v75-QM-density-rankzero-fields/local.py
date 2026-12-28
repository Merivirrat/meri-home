#!/usr/bin/env python3
import itertools,math,json
Dlist=[14,15,21,33,34,46]
co=[[1,0,1,-36,-70],[1,1,1,-10,-10],[1,0,0,-49,-136],[1,1,0,-11,0],[1,0,0,-103,-411],[1,-1,0,-170,-812]]
def pf(n):
    n=abs(n);P=[];p=2
    while p*p<=n:
        if n%p==0:
            P.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:P.append(n)
    return P
def divs(n):
    return [d for i in range(1,math.isqrt(abs(n))+1) if n%i==0 for d in ({i,abs(n)//i} if i*i!=abs(n) else {i})]
def sfdiv(n):
    return sorted({s*math.prod(P) for L in range(len(pf(n))+1) for P in itertools.combinations(pf(n),L) for s in [-1,1]})
def Emodels(A):
    a1,a2,a3,a4,a6=A;b2=a1*a1+4*a2;b4=a1*a3+2*a4;b6=a3*a3+4*a6
    f=lambda x:x**3+b2*x*x+8*b4*x+16*b6
    roots=[r for r in ([0] if b6==0 else [])+([s*d for d in divs(16*b6) for s in [-1,1]] if b6 else [s*d for d in divs(8*b4) for s in [-1,1]] if b4 else []) if f(r)==0]
    # quadratic factor if b6=0 and b4=0 (nonsingular prohibits repeated 0).
    out=[]
    for r in sorted(set(roots)):
        a,b=3*r+b2,3*r*r+2*b2*r+8*b4
        while a%4==0 and b%16==0:a//=4;b//=16
        assert b and a*a!=4*b
        out.append((a,b))
    return out
def loc(a,b,d,p,k):
    m=p**k
    S={x*x%m for x in range(m)}
    # Homogeneity allows scale by a unit to v=1 or u=1.
    return any((d*u**4+a*u*u+b//d)%m in S for u in range(m)) or any((d+a*v*v+(b//d)*v**4)%m in S for v in range(0,m,p))
def cert(a,b):
    ok=[];rejected={}
    for d in sfdiv(b):
        if d<0 and b//d<0 and (a<=0 or a*a<4*b):
            rejected[d]='real';continue
        found=False
        # Every odd possible obstruction prime included, plus successively
        # powers at the small primes. Larger primes only first power.
        primes=sorted({2,3,*pf(b*(a*a-4*b))})
        for p in primes:
            for k in range(1,(9 if p==2 else 6 if p==3 else 4 if p<=13 else 3 if p<=31 else 2)):
                if p**k>30000:break
                if not loc(a,b,d,p,k):
                    rejected[d]=[p,k];found=True;break
            if found:break
        if not found:ok.append(d)
    return ok,rejected
def rankcert(a,b):
    u,r=cert(a,b);v,s=cert(-2*a,a*a-4*b)
    return {'A':a,'B':b,'image1':u,'excluded1':r,'image2':v,'excluded2':s,'upper_product':len(u)*len(v)}
def test(D,X):
    for a,b in Emodels(co[Dlist.index(D)]):
        if X!=1:a*=X;b*=X*X
        T=rankcert(a,b)
        if T['upper_product']<=4:return T
    return None
if __name__=='__main__':
    out=[]
    for X,Ds in [(1,Dlist),(-87,[15]),(-159,[33]),(-231,[21,33]),(-536,[14]),(-1784,[46])]:
        for D in Ds:
            t=test(D,X)
            print('TEST',X,D,t and t['upper_product'],flush=True)
            if t:out.append(dict(disc=X,D=D,certificate=t))
    print(json.dumps(out,indent=2))
