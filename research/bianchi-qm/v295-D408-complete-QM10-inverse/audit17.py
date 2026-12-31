# Independent local reduction trace audit. No PARI/Sage.
p=17
r=next(x for x in range(p) if x**3%p==3)
A=(-234)%p;B=(-135)%p
class Field:
    def __init__(self,quad):self.quad=quad
    def f(self,a):return (a%p,0)
    def add(self,x,y):return ((x[0]+y[0])%p,(x[1]+y[1])%p)
    def neg(self,x):return ((-x[0])%p,(-x[1])%p)
    def sub(self,x,y):return self.add(x,self.neg(y))
    def mul(self,x,y):
        a,b=x;c,d=y
        return ((a*c-b*d*r*r)%p,(a*d+b*c-b*d*r)%p)
    def pow(self,x,n):
        z=self.f(1)
        while n:
            if n%2:z=self.mul(z,x)
            n//=2;x=self.mul(x,x)
        return z
    def div(self,x,y):
        assert y!=self.f(0);return self.mul(x,self.pow(y,(p**2 if self.quad else p)-2))
    def times(self,n,x):return self.mul(self.f(n),x)
    def epadd(self,P,Q):
        if P is None:return Q
        if Q is None:return P
        x,y=P;u,v=Q
        if x==u:
            if self.add(y,v)==self.f(0):return None
            m=self.div(self.add(self.add(self.times(3,self.mul(x,x)),self.times(2*A,x)),self.f(B)),self.times(2,y))
        else:m=self.div(self.sub(v,y),self.sub(u,x))
        t=self.sub(self.sub(self.sub(self.mul(m,m),self.f(A)),x),u)
        return t,self.sub(self.mul(m,self.sub(x,t)),y)
    def epmul(self,n,P):
        Q=None
        for _ in range(n):Q=self.epadd(Q,P)
        return Q
    def g(self,t):
        t2=self.mul(t,t)
        return (self.add(self.add(self.times(108,t2),self.times(156,t)),self.f(225)),
                self.add(self.add(self.times(2268,t2),self.times(3276,t)),self.f(4716)))
    def R(self,u,y,t):
        z=self.times(u,t);i=self.div(self.f(1),z);X=self.add(z,i)
        if X==self.f(-2):return None
        Y=self.div(self.times(y,self.add(z,self.f(1))),self.mul(z,z))
        w=self.add(X,self.f(2))
        return (self.sub(self.div(self.f(8),w),self.f(3)),self.div(self.times(8,Y),self.mul(w,w)))
F,G=Field(False),Field(True)
ts=[F.f(r),(0,1)];fields=[F,G];Gs=[f.g(t) for f,t in zip(fields,ts)]
assert all(f.epmul(6,P) is None and f.epmul(2,P) is not None and f.epmul(3,P) is not None for f,P in zip(fields,Gs))
s=set()
for n in range(6):
 for e in range(2):
  s.add(tuple(f.epadd(f.epmul(n,P),(f.f(0),f.f(0)) if e else None) for f,P in zip(fields,Gs)))
hits=[]
for u in range(1,17):
 for y in range(17):
  if (y*y+243*u**6+138*u**3+27)%17:continue
  row=tuple(f.epmul(2,f.R(u,y,t)) for f,t in zip(fields,ts))
  if row in s:hits.append((u,y))
assert hits==[(1,0),(8,0)]
assert all(y*y%17!=z%17 for z in (-27,-243) for y in range(17))
print("PASS independent F17 and F289 simultaneous trace:",r,hits)
