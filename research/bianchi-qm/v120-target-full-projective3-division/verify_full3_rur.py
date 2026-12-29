"""Exact verification over K[q]/(R): f=h²+c u³ for all 40 projective 3-division classes."""
import pathlib,json,sympy as S,time
here=pathlib.Path(__file__).resolve().parent;data=json.loads((here/'full3_rur_index.json').read_text())
for block in data['sources']:
 block['numerator_polynomials']=[json.loads((here/name).read_text())for name in block['numerator_files']]
x=S.symbols('x');w=S.sqrt(-19);K=S.QQ.algebraic_field(w)
def poly(co):return S.Poly(sum((S.Rational(a)+S.Rational(b)*w)*x**j for j,(a,b) in enumerate(co)),x,domain=K)
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
for block in data['sources']:
 n=block['degree'];R=poly(block['R'])
 P=[poly(i) for i in block['numerator_polynomials']]
 U0,U1,C,H0,H1,H2,H3,Hsq=P;D=R.diff();rr=lambda f:f.rem(R)
 plus=lambda a,b:rr(a+b);times=lambda a,b:rr(a*b)
 Z=poly([['0','0']]);X=S.Poly(x,x,domain=K)
 assert rr(U0+data['k']*U1-X*D).is_zero
 assert rr(H3+data['Hk']*H2-D).is_zero
 # use bounded-degree modular convolution in z
 def conv(a,b):
  out=[Z]*(len(a)+len(b)-1)
  for i,x0 in enumerate(a):
   for j,y0 in enumerate(b):out[i+j]=plus(out[i+j],times(x0,y0))
  return out
 print('degree',n,'coordinate and normalization identities PASS',flush=True)
 h=[H0,H1,H2,H3];u=[U0,U1,D]
 h2=conv(h,h);u3=conv(conv(u,u),u);d4=times(times(D,D),times(D,D));DH=times(D,Hsq)
 f=[S.Poly(2*(a+b*w),x,domain=K)for a,b in pairs[::-1]]
 for i in range(7):
  rem=rr(times(d4,f[i])-times(DH,h2[i])-times(C,u3[i]))
  assert rem.is_zero,(n,i)
  print('degree',n,'coefficient',i,'exact identity PASS',flush=True)
 # irreducibility of R shown by factor script; nonzero via specialization also.
 assert not rr(C).is_zero and not rr(Hsq).is_zero
 assert not rr(times(U1,U1)-4*times(D,U0)).is_zero
 print('degree',n,'nonzero c,H² and separable u PASS',flush=True)
print('all 40 projective division classes certified by exact rational univariate identities',flush=True)
