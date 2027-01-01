#!/usr/bin/env python3
"""Independent F2 and F4 ordinary normal-form trace enumeration."""
def mul(a,b):
    # F4=F2[w]/(w²+w+1), with F2 as the {0,1} subfield.
    c=0
    while b:
        if b&1:c^=a
        b>>=1;a<<=1
        if a&4:a^=7
    return c
for q in [2,4]:
    R=range(q)
    AS={mul(a,a)^a for a in R}
    assert len(AS)==q//2
    reps=[0,next(a for a in R if a not in AS)]
    out=[]
    for a in reps:
        for b in range(1,q):
            n=1+sum(mul(y,y)^mul(x,y)==mul(mul(x,x),x)^mul(a,mul(x,x))^b for x in R for y in R)
            out.append((a,b,q+1-n))
    print('q',q,'ordinary classes (a2,a6,trace)',out)
    if q==2:assert sorted(t[2] for t in out)==[-1,1]
    else:assert sorted(t[2] for t in out)==[-3,-1,-1,1,1,3] and {t[1] for t in out if abs(t[2])==3}=={1}
print('PASS ordinary F2/F4 trace and unique extremal ordinary isomorphism classes')
