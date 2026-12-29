import sympy as S
a,b,c,e,T,D=S.symbols('u0 u1 v0 v1 th d')
# L1 X, L5 Y; L2 and L4 pair, L3 and L6 pair
L=list(map(S.Matrix,[[1,0,0],[T,T,1],[a+b*T,c+e*T,1],[-T,-T,1],[0,1,0],[a-b*T,c-e*T,1]]))
def red(x):return S.rem(S.expand(x),T*T-D,T)
def det(i,j,k):return red(S.Matrix.hstack(L[i-1],L[j-1],L[k-1]).det())
def co(k):return [det(k,2,3),det(1,k,3),det(1,2,k)]
B,C,E=co(4),co(5),co(6)
p=red(E[1]*C[2]*B[0]);q=red(E[2]*C[0]*B[1]);r=red(E[0]*C[1]*B[2]);t=red(E[1]*C[0]*B[2]+E[0]*C[2]*B[1]+E[2]*C[1]*B[0])
print('co4',B,'co5',C,'co6',E)
for x in [p,q,r,t]:
 print('invariant',S.factor(x))
f=red((t-p)**2-4*q*r);g=red((t-r)**2-4*p*q)
for x in [f,g]:
 print('rational',S.factor(x.coeff(T,0)));print('imag',S.factor(x.coeff(T,1)))
H=(D*(e-1)**2+c*c)
f1=S.cancel(f.coeff(T,0)/(4*D*H));g1=S.cancel(g.coeff(T,0)/(4*D*H))
print('f-g',S.factor(f1-g1))
print('sub product elimination',S.factor((f1-g1)/4))
print('resultant in u0',S.factor(S.resultant(f1,g1,a)))
print('signed branch numerator',S.factor(red(2*t-p-r-4*q)))
assert S.expand(red(2*t-p-r-4*q)+4*(c+T*(e-1))*(a*c-D*(1+b*e)))==0
