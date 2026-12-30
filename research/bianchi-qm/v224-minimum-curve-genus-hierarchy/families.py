from sympy import primerange
from sympy.ntheory.modular import crt
from collections import defaultdict
from functools import lru_cache
def smallint(m,M):return m if 2*m<=M else m-M
@lru_cache(None)
def leg(p):
    arr=[-1]*p;arr[0]=0
    for t in range(1,p):arr[t*t%p]=1
    return arr
def tr_full2(p,u,v):
    if u%p==0 or v%p==0 or (u-v)%p==0:return None
    ch=leg(p);return -sum(ch[x*(x-u)*(x-v)%p] for x in range(p))
def tr_one2(p,A,B):
    if B%p==0 or (A*A-4*B)%p==0:return None
    ch=leg(p);return -sum(ch[x*(x*x+A*x+B)%p] for x in range(p))
def find(p,t,fn,start=0):
    for u in range(start,p):
        for v in range(1,p):
            if fn(p,u,v)==t:return (u,v)
    raise Exception(('not found',p,t,fn.__name__))
def roots(D,p):
    C=(D+1)//4
    return [r for r in range(p) if (r*r-r+C)%p==0]
def choose(D,cond,avoid=()):
    for p in primerange(7,100000):
        if p not in avoid and cond(p) and len(roots(D,p))==2:return p
    raise Exception('prime search range')
def combine(D,coeff):
    ps=list(coeff);M=1
    for p in ps:M*=p
    parts=[]
    for j in range(2):
        aa=[];bb=[]
        for p in ps:
            r,s=roots(D,p)
            v=((coeff[p][1][j]-coeff[p][0][j])*pow(s-r,-1,p))%p
            u=(coeff[p][0][j]-v*r)%p
            aa.append(u);bb.append(v)
        parts.append(tuple(smallint(int(crt(ps,cs)[0]),M) for cs in (aa,bb)))
    if parts[1]==(0,0):parts[1]=(M,0)
    return *parts,M
def eval_at(D,coef,p,r):return (coef[0]+coef[1]*r)%p
def make2(D):
    p=choose(D,lambda p:p%100==81)
    q=choose(D,lambda q:q%180==121,(p,))
    specs={p:(2,2),q:(2,6)}
    data={l:tuple(find(l,t,tr_full2,1) for t in ts) for l,ts in specs.items()}
    u,v,M=combine(D,data)
    print('MIN2',D,'primes',p,q,'u',u,'v',v,'u slope',M)
    for l in specs:
        rt=roots(D,l)
        got=tuple(tr_full2(l,eval_at(D,u,l,r),eval_at(D,v,l,r)) for r in rt)
        assert got==specs[l]
        print('local',l,rt,data[l],got)
    print('PASS')
def make3(D):
    p=choose(D,lambda p:p%25==6)
    q=choose(D,lambda q:q%5==1,(p,))
    t=choose(D,lambda t:t%4==1,(p,q))
    specs={p:(2,0),q:(4,2)}
    ns=next(i for i in range(2,t) if leg(t)[i]==-1)
    data={l:tuple(find(l,a,tr_one2) for a in ts) for l,ts in specs.items()}
    data[t]=((0,ns),(0,1))
    A,B,M=combine(D,data)
    print('MIN3',D,'primes',p,q,t,'A',A,'B',B,'A slope',M)
    for l in specs:
        rt=roots(D,l)
        got=tuple(tr_one2(l,eval_at(D,A,l,r),eval_at(D,B,l,r)) for r in rt)
        assert got==specs[l]
        print('local',l,rt,data[l],got)
    rt=roots(D,t)
    for r,sgn in zip(rt,(-1,1)):
        aa=eval_at(D,A,t,r);bb=eval_at(D,B,t,r)
        assert leg(t)[bb]==sgn and leg(t)[(aa*aa-4*bb)%t]==sgn
    print('sign witness',t,rt,data[t],(-1,1))
    print('PASS')
for D in (31,59,23,7):
    make2(D);make3(D)
