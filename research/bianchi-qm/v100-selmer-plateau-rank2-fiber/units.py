import sympy as S,itertools as it
a=S.symbols('a');f=a**3+a*a-14*a+8
# Integral basis [1,a,(a+a²)/2]
u,v,w=S.symbols('u v w')
N=S.factor(S.resultant(f,u+v*a+w*(a+a*a)/2,a));print(N)
nf=S.lambdify((u,v,w),N,modules='math')
roots=list(map(float,S.nroots(f)));print('real roots',roots)
hits={1:[],2:[],11:[],43:[]}
for tup in it.product(range(-10,11),repeat=3):
 n=abs(nf(*tup))
 if n in hits:
  U,V,W=tup
  sig=tuple(int(U+V*x+W*(x+x*x)/2<0) for x in roots)
  hits[n].append((tup,sig))
for n,h in hits.items():
 h.sort(key=lambda x:(sum(abs(t) for t in x[0]),x))
 print('normabs',n,'count',len(h),h[:16])
