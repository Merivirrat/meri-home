"""Independent residue character and binary rank certificate, with
prime-degree-three computations done in F_p[X]/(h), not via
rational norms as in v11. No import of prior routines."""
from pathlib import Path
import json,itertools
ROOT=Path(__file__).resolve().parents[1]
def rd(v,f):return json.loads((ROOT/v/f).read_text())
def rank(V):
    a=[list(v) for v in V]
    k=0
    for i in range(len(a[0])):
        j=next((j for j in range(k,len(a)) if a[j][i]),None)
        if j is None:continue
        a[k],a[j]=a[j],a[k]
        for j in range(k+1,len(a)):
            if a[j][i]:a[j]=[u^v for u,v in zip(a[j],a[k])]
        k+=1
    return k
def bit(z,p):
    z%=p;assert z
    return int(pow(z,(p-1)//2,p)==p-1)
def ev(b,x,p):return sum(u*x**i for i,u in enumerate(b))%p
def unpack(n,d):return [(n>>i)&1 for i in range(d)]
def check183():
    F=rd('v10','fs_test183.json')
    mr=[]
    for p,r,t,b,old in F['M_tests']:
        def ev0(z):return (z[0]+z[1]*b+z[2]*(b*b+b)*pow(2,-1,p))%p
        v=[bit(ev0(U)+r*ev0(V),p) for U,V in F['M_generators']]
        assert v==unpack(old,len(v));mr.append(v)
    kr=[]
    for p,r,t,old in F['K_tests']:
        v=[bit(a+b*r,p) for _,(a,b) in F['K_squareclasses']]
        assert v==unpack(old,len(v));kr.append(v)
    assert rank(mr)==12 and rank(kr)==4
    print('183: recomputed 12+4 quadratic character ranks')
def check(D):
    F=rd('v11',f'livne{D}.json');h=[15,3,-1] if D==1731 else [4,5,0]
    def mul(a,b,p):
        c=[0]*5
        for i in range(3):
            for j in range(3):c[i+j]+=a[i]*b[j]
        for i in (4,3):
            for j in range(3):c[i-3+j]-=c[i]*h[j]
        return tuple(u%p for u in c[:3])
    def power(a,n,p):
        b=(1,0,0)
        while n:
            if n&1:b=mul(a,b,p)
            a=mul(a,a,p);n//=2
        return b
    def ep(g,alpha,p):
        a=(0,0,0)
        for c in g[::-1]:
            a=mul(a,alpha,p);a=((a[0]+c)%p,a[1],a[2])
        return a
    def altalpha(alpha,s,p):
        # other root using discriminant of the cubic: (b-c)^2=disc/h'(alpha)^2
        der=(h[1]+2*h[2]*alpha+3*alpha*alpha)%p
        ds=(2*s if D==1731 else 2*s)%p
        return (-h[2]-alpha+ds*pow(der,-1,p))*pow(2,-1,p)%p
    R=[]
    for p,r,al,expected,_ in F['tests']:
        s=(2*r-1)%p if D==1731 else r
        if al is not None:
            ac=altalpha(al,s,p)
            assert (ac**3+h[2]*ac**2+h[1]*ac+h[0])%p==0 and al!=ac
            def b(g):
                if g[0]=='base':z=ev(g[1],al,p)
                elif g[0]=='conjugate':z=ev(g[1],ac,p)
                elif g[0]=='K':z=g[1][0]+r*g[1][1]
                else:z=ev(g[0],al,p)+r*ev(g[1],al,p)
                return bit(z,p)
        else:
            # in inert cubic extension, conjugate root choice irrelevant
            def b(g):
                if g[0] in ('base','conjugate'):z=tuple(x%p for x in g[1])
                elif g[0]=='K':z=((g[1][0]+r*g[1][1])%p,0,0)
                else:z=tuple((x+r*y)%p for x,y in zip(g[0],g[1]))
                w=power(z,(p**3-1)//2,p)
                assert w in ((1,0,0),(p-1,0,0)),(g,p,w)
                return int(w==(p-1,0,0))
        vals=[b(F['gens'][i]) for i in F['basis_indices']]
        assert vals==expected,(D,p,r,al,vals,expected)
        R.append([int(all(vals[i] for i in mon)) for mon in F['monomials']])
    assert rank(R)==len(F['monomials'])
    print(D,'independently recomputed degree <=3 rank',rank(R))
check183()
for D in (1731,932):check(D)
