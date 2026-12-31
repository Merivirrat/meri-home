"""Arai proof of Prop 6.4: all q below p/4 not inert, including p=2 separately.
Tail bound under ERH from Nprime.py discussion; exact finite sieve."""
exec(open('Nprime.py').read().split('for D in Ds:')[0])
for D in Ds:
    noninert=[q for q in pr if k(D,q)>=0]
    surv=[]
    for p in pr:
        if p%4!=1 or k(D,p)==1:continue
        if all(4*q>=p or k(q,p)==-1 for q in noninert[:32]):
            if all(k(q,p)==-1 for q in noninert[:bisect_left(noninert,(p+3)//4)]):surv.append(p)
    cut=sorted(set(surv)|set(base[D]))
    print('conditional',D,'strong Nprime',surv,'total cut',cut)
