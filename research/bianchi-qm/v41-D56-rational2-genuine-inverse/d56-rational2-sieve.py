"""Bounded exact D56 rational 2-torsion j sieve. No external inputs."""
AP=[1,-2,2,-4,0,0,4,4,2,-6,0,0,-6,6,8,8,8,0,-8,-8,2,6,12,16,14,-2,10,-1,0,-22,10,-6,-6,2,14,-16,-8,12,-20,-24,-4,-4,0,16,-16,-26,14,10,-14,16,-12,18,-6,-16,-8,30,-26,-24,-24,-28,-28,-14,-6,-18,-14,-14,-16,12,2,-26,-18,30,20,16,-8,24,0,-8,22,14,2,18,-8,-8,26,-22,-42,22,32,4,-8,24,38,34,-24,-16,24,16,-6,-14]
def prime(n):return n>=2 and all(n%d for d in range(2,int(n**.5)+1))
pr=[]
for p in range(2,1000):
    if not prime(p):continue
    roots=[b for b in range(p) if (b*b+14)%p==0]
    if roots:pr.extend((p,b,p,(-b)%p) for b in roots)
    else:pr.append((p*p,0,p,None))
pr=sorted(pr)[:len(AP)]
rows=[]
for (q,b,p,w),a in zip(pr,AP):
    if w is None or p<=3 or p==127:continue
    leg=[-1]*p;leg[0]=0
    for x in range(1,p):leg[x*x%p]=1
    good=set()
    for z in range(p):
        if z==4:good.add(z);continue
        j=256*pow(z-3,3,p)*pow((z-4)%p,-1,p)%p
        if j in (0,1728%p):good.add(z);continue
        k=j*pow((1728-j)%p,-1,p)%p
        t=-sum(leg[(x*x*x+3*k*x+2*k)%p] for x in range(p))
        if t*t==a*a:good.add(z)
    rows.append((p,w,good))
surv=[]
for m in (-4,8):
    for s in (1,-1):
        for n in range(-3000,3001):
            if not n:continue
            if all((4+s*pow(2,m,p)*pow((-1+3*w)%p,n,p))%p in good for p,w,good in rows):
                surv.append((m,s,n))
print(len(rows),24000,surv)
assert len(rows)==93 and surv==[(-4,1,2),(8,1,-2)]
