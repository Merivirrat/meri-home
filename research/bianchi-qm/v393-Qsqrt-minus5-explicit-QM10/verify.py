# independent finite-field counts for the descended K=sqrt(-5) equation
C=[(-39771000,-9682200),(-46252800,3409200),(-21504900,12846900),(2780800,5968160),(3324090,867570),(409728,-142356),(4427,-5423)]
for p in (23,29,41,223):
    roots=[r for r in range(p) if (r*r+5)%p==0]
    sq={r*r%p for r in range(p)}
    d=next(t for t in range(1,p) if t not in sq)
    def mul(x,y):
        a,b=x;c,e=y
        return ((a*c+d*b*e)%p,(a*e+b*c)%p)
    sq2={mul((a,b),(a,b)) for a in range(p) for b in range(p)}
    for s in roots:
        coeff=[(a+b*s)%p for a,b in C]
        def eval1(x):
            r=0
            for c in reversed(coeff):r=(r*x+c)%p
            return r
        def eval2(x):
            r=(0,0)
            for c in reversed(coeff):
                a,b=mul(r,x);r=((a+c)%p,b)
            return r
        n1=sum(1 if (v:=eval1(x))==0 else 2 if v in sq else 0 for x in range(p))+(2 if coeff[-1] in sq else 0)
        n2=sum(1 if (v:=eval2((a,b)))==(0,0) else 2 if v in sq2 else 0 for a in range(p) for b in range(p))+(2 if (coeff[-1],0) in sq2 else 0)
        t=(p+1-n1)//2
        assert 2*t==p+1-n1 and n2==p*p+1-2*(t*t-2*p)
        print(p,s,n1,n2,t,t*t)
