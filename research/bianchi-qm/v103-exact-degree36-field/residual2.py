import sympy as S
from sympy import primerange
from collections import Counter
x=S.symbols('x');pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
def factors(p,w):
 f=2*sum((a+b*w)%p*x**i for i,(a,b) in enumerate(pairs))
 P=S.Poly(f,x,modulus=p)
 # If degree 5, include one root at infinity; exclude nonsquarefree.
 if S.degree(P.gcd(P.diff()))>0 or P.degree()<5:return None
 fac=S.factor_list(P)[1]
 degs=[g.degree() for g,e in fac for _ in range(e)]+[1]*(6-P.degree())
 return tuple(sorted(degs))
def tr_parity(degs):
 # representation on even subsets / all-ones of 6 branch roots,
 # trace mod2 equals parity of number of fixed roots.
 return degs.count(1)%2
stats=Counter();witness={}
for p in primerange(7,1000):
 p=int(p)
 if p in [19,43]:continue
 roots=[w for w in range(p) if (w*w+19)%p==0]
 if len(roots)!=2:continue
 fs=[factors(p,w) for w in roots]
 if None in fs:continue
 key=tuple(fs);stats[key]+=1
 if key not in witness:witness[key]=(p,*roots)
print('joint sextic cycle type counts')
for k,v in sorted(stats.items()):print(k,v,'witness',witness[k])
