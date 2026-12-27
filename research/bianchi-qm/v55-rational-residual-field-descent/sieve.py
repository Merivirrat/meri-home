import json,glob,math,functools
def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,math.isqrt(p)+1))]
PRIMES=primes(1000)
def fac(n):
    r=[]
    for p in PRIMES:
        if p*p>n:break
        if n%p==0:
            e=0
            while n%p==0:n//=p;e+=1
            r.append((p,e))
    if n>1:r.append((n,1))
    return r
def kronecker(D,p):
    if p==2:return 0 if D%2==0 else (1 if D%8 in [1,7] else -1)
    a=pow(D%p,(p-1)//2,p)
    return -1 if a==p-1 else a
def spec(D,r):
    # Each split p contributes two adjacent Norm p primes. We only use squares.
    N=int(r['level'].split('.')[0])
    places=[]
    for p in PRIMES:
        x=kronecker(-D,p)
        places.extend([(p,p,x)]*(1+x) if x>=0 else [(p*p,p,x)])
    places.sort()
    assert len(places)>=len(r['aps'])
    d={}
    for (q,p,x),a in zip(places,r['aps']):
        if p in d or x==0 or N%p==0 or not isinstance(a,int):continue
        vals=[a*a] if x==1 else [2*p+a,2*p-a]
        sq=tuple(sorted(set(v for v in vals if v>=0 and math.isqrt(v)**2==v)))
        if not sq:raise ValueError((r['label'],p,a))
        d[p]=sq
    return tuple(sorted(d.items()))
@functools.lru_cache(None)
def ap_sq(A,p):
    a1,a2,a3,a4,a6=A
    if p==2:
        num=sum((y*y+a1*x*y+a3*y-x*x*x-a2*x*x-a4*x-a6)%p==0 for x in range(p) for y in range(p))+1
        return (p+1-num)**2
    c=0
    for x in range(p):
        d=((a1*x+a3)**2+4*(x*x*x+a2*x*x+a4*x+a6))%p
        if d:
            c+=1 if pow(d,(p-1)//2,p)==1 else -1
    return c*c
R=[r for r in json.load(open('private-source.json')) if r['D'] in [1803,2019] and abs(r['bc'])==1 and not r['cm'] and r['suffix']=='a']
def ab(u,v,A,B):
 return (A*u*u+3*B*u*v-(A*A//3)*v*v, B*u**3-(2*A*A//3)*u*u*v-A*B*u*v*v-((2*A**3)//27+B*B)*v**3)
def constraint(A,B,p,vals):
 good=set()
 for u in range(p):
  a,b=ab(u,1,A,B)
  if (4*a**3+27*b*b)%p==0 or ap_sq((0,0,0,a%p,b%p),p) in vals:good.add(u)
 a,b=ab(1,0,A,B)
 if (4*a**3+27*b*b)%p==0 or ap_sq((0,0,0,a%p,b%p),p) in vals:good.add(p)
 return good
def checked(A,B,p,vals):
 while A%p**4==0 and B%p**6==0:A//=p**4;B//=p**6
 if (4*A**3+27*B*B)%p==0:return False
 return ap_sq((0,0,0,A%p,B%p),p) in vals
def sieve(r,Bnd):
 D=r['D'];F={1803:(-1,8,-28),2019:(0,-2,-20)}[D];c2,c1,c0=F
 A=3*(3*c1-c2*c2);B=2*c2**3-9*c2*c1+27*c0
 sp=spec(D,r);tests=[(p,constraint(A,B,p,vv),vv) for p,vv in sp if p not in [2,3]]
 tests.sort(key=lambda z:len(z[1])/(z[0]+1))
 print('CASE',D,A,B,'tests',[(p,len(vv),p+1) for p,vv,_ in tests],flush=True)
 surv=[]
 # Precompute allowed u residues for each v mod p, so no inverse inner loop.
 tbl=[(p,[{(v*x)%p for x in G if x<p} if v else ({0} if p not in G else set(range(p))) for v in range(p)]) for p,G,_ in tests]
 for v in range(Bnd+1):
  block=[(p,T[v%p]) for p,T in tbl]
  for u in range(-Bnd,Bnd+1):
   if all(u%p in T for p,T in block):
    if math.gcd(u,v)!=1:continue
    a,b=ab(u,v,A,B)
    if all(checked(a,b,p,vals) for p,_,vals in tests):
      surv.append([u,v,a,b]);print('SURV',u,v,a,b,flush=True)
 print('END',len(surv),flush=True)
 return surv
out={str(r['D']):sieve(r,int(__import__('sys').argv[1])) for r in R}
json.dump(out,open('bc-unmatch-rational-survivors.json','w'))
