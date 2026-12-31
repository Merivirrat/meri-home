import sympy as S
u,v,w=S.symbols('u v w')
def P(a):return S.Poly(a,u,v,w,domain=S.QQ)
def C(a,b=0):return (P(a),P(b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,b):return a[0]*b[0]+54*a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]
def sq(a):return mul(a,a)
def t2(a):return add(a,a)
def conj(a):return (a[0]+a[1],-a[1])
A=C(S.Rational(135,243),S.Rational(16,243));t=C(u,v);W=C(w);j=sub(W,t)
U=sub(mul(A,sq(W)),sq(t));V=t2(mul(t,j));Z=t2(mul(W,j))
d0=add(sq(U),t2(mul(A,mul(V,Z))));d1=add(t2(mul(U,V)),mul(A,sq(Z)));d2=add(sq(V),t2(mul(U,Z)))
assert d1==d2
n=sub(d0,mul(A,d2));d=sub(d0,d1);g=sub(mul(n,conj(d)),mul(conj(n),d));assert g[1]==-2*g[0]
f=g[0].clear_denoms()[1].primitive()[1]
open('plane.gp','w').write('FF='+str(f.as_expr()).replace('**','^')+';\n')
print(len(f.terms()),f.total_degree())
with open('x9-terms.txt','w') as out:
    for exps,c in f.terms():
        print(c,*exps,file=out)
