"""Exact finite-field calibration of the determinant constant at 5 and 7.
No floating-point arithmetic, database data, or transcendental evaluation.
"""
import itertools
import numpy as np
import sympy as s
x,y,z,t=s.symbols('x y z t')
mon=[x*x,x*y,x*z,y*y,y*z,z*z]
controls=[(5,[-1,0,0,0,1,0],[1,0,0,1,0,1],[(1,0,0),(1,2,3)],[0,-80,0,200]),
          (7,[-1,0,0,0,1,0],[4,1,3,1,6,3],[(1,1,1),(1,1,3)],[5,-87,314,-5563])]
class FF:
    def __init__(self,p,k):
        self.p=p;self.k=k;self.q=q=p**k
        if k==1:self.f=(0,)
        else:
            self.f=next(f for f in itertools.product(range(p),repeat=k)
                if f[0] and s.Poly(t**k+sum(f[i]*t**i for i in range(k)),t,modulus=p).is_irreducible)
        self.add=np.empty((q,q),dtype=np.uint16);self.mul=np.empty((q,q),dtype=np.uint16)
        b=np.arange(q)[None,:];bd=[b//p**i%p for i in range(k)]
        for lo in range(0,q,32):
            hi=min(lo+32,q);a=np.arange(lo,hi)[:,None];ad=[a//p**i%p for i in range(k)]
            self.add[lo:hi]=sum((ad[i]+bd[i])%p*p**i for i in range(k))
            c=[np.zeros((hi-lo,q),dtype=np.int64)for _ in range(2*k-1)]
            for i in range(k):
                for j in range(k):c[i+j]+=ad[i]*bd[j]
            for i in range(2*k-2,k-1,-1):
                for j in range(k):c[i-k+j]-=c[i]*self.f[j]
            self.mul[lo:hi]=sum(c[i]%p*p**i for i in range(k))
        chi=np.full(q,-1,dtype=np.int8);chi[0]=0
        chi[self.mul[np.arange(1,q),np.arange(1,q)]]=1
        assert np.sum(chi==1)==(q-1)//2
        self.chi=chi
    def eval(self,Q,L,X,Y,Z):
        a,b,c=[self.mul[u,u]for u in (X,Y,Z)]
        m=[a,self.mul[X,Y],self.mul[X,Z],b,self.mul[Y,Z],c]
        ans=1
        for coeff in Q:
            v=0
            for d,M in zip(coeff,m):
                if d%self.p:v=self.add[v,self.mul[d%self.p,M]]
            ans=ans*self.chi[v]
        for l in L:
            v=0
            for d,M in zip(l,(X,Y,Z)):
                if d%self.p:v=self.add[v,self.mul[d%self.p,M]]
            ans=ans*self.chi[v]
        return int(np.sum(ans,dtype=np.int64))
    def count(self,Q,L):
        n=np.arange(self.q);affine=0
        for lo in range(0,self.q,32):affine+=self.eval(Q,L,n[lo:lo+32,None],n[None,:],1)
        infinity=self.eval(Q,L,1,n,0)+self.eval(Q,L,0,1,0)
        return affine,infinity

def factors(p,Q,L):
    qs=[sum(a*m for a,m in zip(c,mon))for c in Q]
    A=[s.hessian(f,(x,y,z))/2 for f in qs];point=s.Matrix(L[0]).cross(s.Matrix(L[1]))
    D=[a.det()for a in A]+[f.subs(dict(zip((x,y,z),point)),simultaneous=True)for f in qs]
    for l in L:
        j=next(i for i in range(3)if l[i]%p);u,v=[(x,y,z)[i]for i in range(3)if i!=j]
        subs=-sum(l[i]*(x,y,z)[i]for i in range(3)if i!=j)/l[j]
        # Degree-two binary forms: univariate resultant after dehomogenization.
        # If one leading coefficient vanishes, use the fixed-degree Sylvester
        # determinant (both padded to degree two).
        a,b=[s.Poly(s.expand(f.subs((x,y,z)[j],subs)).subs(v,1),u)for f in qs]
        ar=[a.nth(i)for i in (2,1,0)];br=[b.nth(i)for i in (2,1,0)]
        R=s.Matrix([ar+[0],[0]+ar,br+[0],[0]+br]).det()
        D.append(R*l[j]**4)
    N=[-(s.Matrix(l).T*a.adjugate()*s.Matrix(l))[0]for a in A for l in L]+[s.discriminant((A[0]+t*A[1]).det(),t)]
    def mod(v):return int(s.numer(v))%p*pow(int(s.denom(v)),-1,p)%p
    dh=list(map(mod,D));dn=list(map(mod,N));assert all(dh+dn)
    prod=mod(s.prod(D+N));print('  H factors',D,'mod',dh,'N factors',N,'mod',dn,'product',prod,flush=True)
    return prod

for p,C,D,L,expected in controls:
    print('p',p,'C,D',C,D,'lines',L,flush=True)
    prod=factors(p,[C,D],L);S=[]
    for k in (1,2,3,4):
        F=FF(p,k);a,b=F.count([C,D],L);S.append(a+b)
        print('  f',k,'irreducible coefficients',F.f,'affine/infinity',(a,b),'S',a+b,flush=True)
    assert S==expected
    e=[1]
    for j in range(1,5):
        a=sum((-1)**(i-1)*e[j-i]*S[i-1]for i in range(1,j+1));assert a%j==0;e.append(a//j)
    assert e[4]!=0 and pow(prod,(p-1)//2,p)==1
    print('  e0,...,e4',e,'nonzero middle => det+',flush=True)
print('constant square modulo 5 and 7; among ±1,±2 uniquely +1')
