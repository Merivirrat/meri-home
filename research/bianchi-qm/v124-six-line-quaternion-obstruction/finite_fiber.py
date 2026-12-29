import sympy as S,itertools
p=101
L=[(1,3,71),(0,1,93),(1,98,30),(1,17,35),(0,1,10),(1,84,66)]
A,B,C=S.symbols('A B C')
for ids in [(0,1,2),(3,4,5)]:
 M=S.Matrix([L[i]for i in ids]);N=M.inv_mod(p)
 rest=[i for i in range(6)if i not in ids]
 pols=[]
 for i in rest:
  a,b,c=map(int,list((S.Matrix([L[i]])*N).applyfunc(lambda x:x%p)))
  pols.append(-B*B*a*a-C*C*b*b-A*A*c*c+2*B*C*a*b+2*A*B*a*c+2*A*C*b*c)
 # Compact projective fiber including singular quadratic forms.
 for chart,variables in [({A:1},(B,C)),({A:0,B:1},(C,)),({A:0,B:0,C:1},())]:
  pp=[f.subs(chart)for f in pols]
  if variables:
   G0=S.groebner(pp,*variables,modulus=p)
   assert G0.is_zero_dimensional or list(G0)==[1]
   print('compact chart',chart,'zero or empty',G0.polys)
  else: print('remaining vertex admissible?',all(int(f)%p==0 for f in pp))
 # ABC nonzero, normalize A=1, use saturation variable to exclude degenerate quadratic.
 z=S.symbols('z')
 G=S.groebner([f.subs(A,1)for f in pols]+[z*B*C-1],z,B,C,modulus=p)
 print(ids,'zero-dimensional',G.is_zero_dimensional,'Groebner',G.polys)
 assert G.is_zero_dimensional
