# Symbolic structure-constant and orthogonality audit.
import sympy as S
a,b=S.symbols('a b', nonzero=True)
def mul(u,v):
 x,y,z,w=u; X,Y,Z,W=v
 return S.Matrix([x*X+a*y*Y+b*z*Z-a*b*w*W,x*Y+y*X-b*z*W+b*w*Z,x*Z+z*X+a*y*W-a*w*Y,x*W+w*X+y*Z-z*Y])
def bracket(u,v): return mul(u,v)-mul(v,u)
def B(u,v):return -mul(u,v)[0]
I,J,K=[S.eye(4)[:,i] for i in [1,2,3]]
assert bracket(I,J)==2*K
assert bracket(J,K)==-2*b*I
assert bracket(K,I)==-2*a*J
u=S.Matrix([0,*S.symbols('u1:4')]);v=S.Matrix([0,*S.symbols('v1:4')]);w=bracket(u,v)
assert w[0]==0 and S.expand(B(w,u))==0 and S.expand(B(w,v))==0
assert S.factor(S.Matrix.hstack(bracket(I,J),bracket(J,K),bracket(K,I))[1:,:].det())==8*a*b
print('symbolic Lie brackets, trace orthogonality and full derived rank PASS')
