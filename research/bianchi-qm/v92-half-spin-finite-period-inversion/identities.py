import sympy as s
z,X,v=s.symbols('z X v')
B=(z*z+3)/3
D=z*(z*z-9)/18
f=lambda x:s.factor((x-B)**3-3*D**2*(x-B)-(18/z)*D**3)
p=(z-1)**2;r=(z+1)**2
assert s.simplify(f(p)/p+z*z*(z-3)**3*(z+9)/108)==0
assert s.simplify(f(1)+z*z*(z**4+54*z*z-243)/108)==0
assert s.simplify(f(r)/r+z*z*(z+3)**3*(z-9)/108)==0
print('f(p)/p=',s.factor(f(p)/p),'f(1)=',f(1),'f(r)/r=',s.factor(f(r)/r))
Z=18/(v**3-3*v)
x=(Z**2+3)/3+Z*(Z**2-9)/18*v
assert s.factor(x-v**2*(v**2-9)**2/(v**2-3)**3)==0
for sign in [-1,1]:
 lhs=(Z+sign)**2-x
 rhs=Z*(Z+3*sign)/18*(12-(Z-3*sign)*v)
 assert s.factor(lhs-rhs)==0
 assert s.factor(12-(Z-3*sign)*v-sign*3*(v+3*sign)**2*(v-2*sign)/(v*v-3))==0
print('x/p/r factor identities correct')
# Verify the valuation rescaling assignments and closure of zero pattern.
# At z=infinity v0=0, define rows L4,L5,L6.
V=[[-2,0,2],[0,-1,0],[-3,0,0]]
rr=[0,1,1];cc=[2,0,-1];new=[[V[i][j]+rr[i]+cc[j] for j in range(3)]for i in range(3)]
# Row order L5,L6 differs from the assignment of the paper, still works only if r2=r3.
assert new==[[0,0,1],[3,0,0],[0,1,0]]
assert sum(rr)+sum(cc)==3
# at z=1 v0=3
V1=[[2,0,2],[0,-2,0],[0,0,0]]
rr1=[-2,0,0];cc1=[0,2,0];new1=[[V1[i][j]+rr1[i]+cc1[j] for j in range(3)]for i in range(3)]
assert new1==[[0,0,0],[0,0,0],[0,2,0]]
assert sum(rr1)+sum(cc1)==0
print('normalized valuations z=infty and z=1',new,new1)
# The normalized matrices have no 4-fold concurrence. For infinity all minors 2x2 have unique nonzero product; z=1 has one zero and det unit.
from itertools import combinations
for rows in combinations(range(3),2):
 for cols in combinations(range(3),2):
  a,b=rows;c,d=cols
  assert sum([new[a][c]==new[b][d]==0,new[a][d]==new[b][c]==0])==1
print('infinity 2x2 support all nonzero')
