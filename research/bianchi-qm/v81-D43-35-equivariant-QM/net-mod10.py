def mul(a,b,p):return ((a[0]*b[0]-10*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
def power(a,k,p):
 s=(1,0)
 for _ in range(k):s=mul(s,a,p)
 return s
def polpow(a,n,p):
 f=[(1,0)]
 for _ in range(n):
  g=[(0,0)]*(len(f)+1)
  for i,c in enumerate(f):
   d=mul(c,a,p);g[i]=((g[i][0]+d[0])%p,(g[i][1]+d[1])%p)
   g[i+1]=((g[i+1][0]+c[0])%p,(g[i+1][1]+c[1])%p)
  f=g
 return f
def convol(f,g,p):
 h=[(0,0)]*(len(f)+len(g)-1)
 for i,a in enumerate(f):
  for j,b in enumerate(g):
   d=mul(a,b,p);t=h[i+j];h[i+j]=((t[0]+d[0])%p,(t[1]+d[1])%p)
 return h
def net(a,b,c,p,h):
 assert (a*a+2*b*b+c*c)%p==0
 hb=(h[0],-h[1]);assert mul(h,hb,p)==(pow(5,-1,p),0)
 ell=[(10*(a*a+b*b),2*a*b),(16*a*c,-12*b*c),(-30*a*a+450*b*b,30*a*b),(0,-40*b*c),(30*a*a-450*b*b,30*a*b),(-16*a*c,-12*b*c),(-10*(a*a+b*b),2*a*b)]
 m=[0,1,1,2,2,3,3];f=[(0,0)]*7
 for k in range(7):
  q=power(h,k-3,p) if k>=3 else power(hb,3-k,p)
  q=mul(q,(0,pow(5,m[k]+max(0,3-k),p)),p);q=mul(q,ell[k],p)
  g=convol(polpow((0,-1),k,p),polpow((0,1),6-k,p),p)
  for i in range(7):
   d=mul(g[i],q,p);f[i]=((f[i][0]+d[0])%p,(f[i][1]+d[1])%p)
 assert all(t[1]==0 for t in f)
 return [t[0] for t in f]
def trim(f):
 while f and f[-1]==0:f.pop()
 return f
def gcd(f,g,p):
 f=trim(f[:]);g=trim(g[:])
 while g:
  inv=pow(g[-1],-1,p)
  while len(f)>=len(g):
   u=f[-1]*inv%p;d=len(f)-len(g)
   for i,v in enumerate(g):f[i+d]=(f[i+d]-u*v)%p
   trim(f)
  f,g=g,f
 return f
def ev(f,x,p):
 v=0
 for a in reversed(f):v=(v*x+a)%p
 return v
def trace(f,p):
 g=trim(f[:])
 if len(g)<6 or len(gcd(g,[i*g[i]%p for i in range(1,len(g))],p))!=1:return None
 ls=[0]+[1 if pow(x,(p-1)//2,p)==1 else -1 for x in range(1,p)]
 s=sum(ls[ev(g,x,p)] for x in range(p))+ls[f[-1]]
 return -s
