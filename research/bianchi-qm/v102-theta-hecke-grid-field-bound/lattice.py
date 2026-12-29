import sympy as S,itertools as it
def qmul(x,y):
 a,b,c,d=x;e,f,g,h=y
 return S.Matrix([a*e-b*f+3*c*g+3*d*h,
                  a*f+b*e-3*c*h+3*d*g,
                  a*g+c*e-b*h+d*f,
                  a*h+d*e+b*g-c*f])
I=S.Matrix([1,0,0,0]);i=S.Matrix([0,1,0,0]);j=S.Matrix([0,0,1,0]);k=qmul(i,j);w=(I+i+j+k)/2
O=S.Matrix.hstack(I,i,j,w)
def N(x):a,b,c,d=x;return a*a+b*b-3*c*c-3*d*d
assert all(all(v.q==1 for v in O.inv()*qmul(x,y)) for x in O.columnspace() for y in O.columnspace())
print('maximal order basis closure; pairing diag',[-N(v)*2 for v in [I,i,j,k]])
print('O index two L; determinant of 2N pairing',S.det(O.T*S.diag(-2,-2,6,6)*O))
assert N(I+i+j)==-1 and N(qmul(j,I+i+j))==3
# Finite orthogonal group of L/2L, norm mod4 is minus Hamming weight.
c=15
def weight(x):return x.bit_count()
def action(p,x):return sum((1<<p[i]) for i in range(4) if x>>i&1)
def quotient(x):return min(x,x^c)
Q=sorted(set(quotient(x) for x in range(16) if weight(x)%2==0))
ker=[]
for p in it.permutations(range(4)):
 if all(quotient(action(p,x))==x for x in Q):ker.append(p)
assert len(ker)==4
print('S4→S3 kernel',ker)
