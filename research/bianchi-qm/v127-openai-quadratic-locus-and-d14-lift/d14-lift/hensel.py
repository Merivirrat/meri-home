"""Explicit unique 31-adic solution in the v125 fixed-node chart."""
import json, itertools, math, pathlib
import sympy as S
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'pair_rank18_control_more.json').read_text())
A=json.loads((here/'jacobian_certificate_p31.json').read_text())['matrix']
p=31
M=S.Matrix([r[:15] for r in A]).inv_mod(p)
v=D['first']['xyz']+D['first']['T']+D['second']['F'][1:]
high=D['high']; low=D['low']; N=[1,20,30]
mons=[(i,j,3-i-j) for i in range(4) for j in range(4-i)]
def calc(v,m):
 def pt(s):return ((s*s-1)%m,s*(s*s-1)%m,1)
 def cross(a,b):return ((a[1]*b[2]-a[2]*b[1])%m,(a[2]*b[0]-a[0]*b[2])%m,(a[0]*b[1]-a[1]*b[0])%m)
 def nz(x): return any(t%p for t in x)
 s=v[:3]; t=v[3:6]; F=[23]+v[6:]
 H=[cross(pt(i),pt(j)) for i,j in zip(s,s[1:]+s[:1])]
 U=[(-q[0]*pow(q[1],-1,m)-i-j)%m for q,i,j in zip(H,s,s[1:]+s[:1])]
 L=H+[(-u-2*r,1,-u-2*r-u*r*r) for u,r in zip(U,t)]
 def f(P):return sum(c*pow(P[0],i,m)*pow(P[1],j,m)*pow(P[2],k,m) for c,(i,j,k) in zip(F,mons))%m
 def grad(P,h):
  out=0
  for c,mm in zip(F,mons):
   if mm[h]:
    ex=list(mm);ex[h]-=1
    out+=c*mm[h]*math.prod(pow(a,b,m) for a,b in zip(P,ex))
  return out%m
 VV=[cross(L[high[i]],L[high[(i+1)%3]]) for i in range(3)]
 UU=[cross(L[i],L[j]) for i,j in zip(high,low)]
 eq=[(r*r+2*u*r+1)%m for r,u in zip(t,U)]+[f(P) for P in VV+UU]
 for P,j in zip(UU,low):
  a,b,c=L[j];Vs=[(b,-a,0),(c,0,-a),(0,c,-b)]
  V=next(V for V in Vs if nz(cross(P,V)))
  R=[0]*4
  for f0,(i,j,k) in zip(F,mons):
   for a,b,c in itertools.product(range(i+1),range(j+1),range(k+1)):
    R[a+b+c]=(R[a+b+c]+f0*math.comb(i,a)*math.comb(j,b)*math.comb(k,c)*pow(P[0],i-a,m)*pow(V[0],a,m)*pow(P[1],j-b,m)*pow(V[1],b,m)*pow(P[2],k-c,m)*pow(V[2],c,m))%m
  eq.append((R[2]*R[2]-4*R[1]*R[3])%m)
 eq.extend(grad(N,r) for r in range(3))
 return eq,L
assert not any(calc(v,p)[0])
# independent finite-difference exact derivative in p²
orig=calc(v,p*p)[0]
for j in range(15):
 w=v.copy(); w[j]+=p
 ds=[((b-a)//p)%p for a,b in zip(orig,calc(w,p*p)[0])]
 assert ds==[row[j]%p for row in A],(j,ds)
prec=80
for n in range(1,prec):
 m=p**n
 eq,_=calc(v,m*p)
 assert all(x%m==0 for x in eq)
 w=-M*S.Matrix([x//m for x in eq])
 v=[x+m*(int(d)%p) for x,d in zip(v,w)]
 assert not any(calc(v,m*p)[0])
m=p**prec
eq,L=calc(v,m)
assert not any(eq)
Ln=[[int(a)*pow(int(r[0]),-1,m)%m for a in r] for r in L]
print('precision',prec,'digits, all15 equations zero; normalized six line coefficients')
print(Ln)
(here/'hensel_certificate.json').write_text(json.dumps({'prime':p,'precision':prec,'modulus':m,'variables':v,'normalized_lines':Ln},indent=2)+'\n')
