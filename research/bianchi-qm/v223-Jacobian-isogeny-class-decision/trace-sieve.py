from pathlib import Path
import ast,collections,math
base=Path('../v220-bianchi-paramodular-occurrence-bridge')
positive={(int(d),lab) for d,lab,*_ in [l.split('\t') for l in Path('../v222-genus2-Weil-descent/genus2.tsv').read_text().splitlines()[1:]]}
P={D:ast.literal_eval((base/f'd{D}-primes.txt').read_text()) for D in (31,59)}
R={D:{r.split()[1]+'-'+r.split()[2]:ast.literal_eval(r.split()[-1]) for r in (base/f'd{D}.txt').read_text().splitlines()} for D in (31,59)}
hist=collections.Counter(); exceptions=[]
for l in (base/'lifts.tsv').read_text().splitlines()[1:]:
    d,lab,conj,N,L=l.split('\t');D=int(d);N=int(N)
    if (D,lab) in positive:continue
    a,b=R[D][lab],R[D][conj]
    ps=collections.defaultdict(list)
    for i,(q,h,p,f) in enumerate(P[D]):
        if f==1 and p!=D and N%p!=0:ps[p].append(i)
    ds={p:a[ii[0]]-b[ii[0]] for p,ii in ps.items() if len(ii)==2}
    # both conjugate label traces must be the swapped values.
    assert all(a[ii[0]]==b[ii[1]] and a[ii[1]]==b[ii[0]] for p,ii in ps.items() if len(ii)==2)
    ds={p:v for p,v in ds.items() if v!=0}
    assert len(ds)>1
    g=math.gcd(*ds.values());hist[g]+=1
    # For odd ℓ not among supporting p, it divides g. For ℓ in support,
    # test gcd after removing its own p. If at least 2 nonzero d exist, no zero gcd.
    def fac(n):
        n=abs(n);out=set();k=2
        while k*k<=n:
            if n%k==0:
                out.add(k)
                while n%k==0:n//=k
            k+=1
        if n>1:out.add(n)
        return out
    Ls=fac(g)|set(ds)
    poss=sorted(ell for ell in Ls if ell%2 and math.gcd(*(v for p,v in ds.items() if p!=ell))%ell==0)
    if poss:exceptions.append((D,lab,poss))
    print(D,lab,'gcd',g,'poss',poss,'nonzero rows',sorted(ds.items()))
print('hist',dict(sorted(hist.items())),'N',sum(hist.values()))
print('exceptions',exceptions)
