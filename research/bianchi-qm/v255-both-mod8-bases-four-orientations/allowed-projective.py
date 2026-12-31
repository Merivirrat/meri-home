"""Small t's (u+v*a)/w using ONLY transposition-signed parities from the source."""
import ast,pathlib
P,A=(ast.literal_eval(s.split('=',1)[1][:-1]) for s in pathlib.Path('source-traces.gp').read_text().strip().splitlines())
def sqsg(e,p):return pow(e%p,(p-1)//2,p)
for w,ap in zip(P,A):
 _,b,p,f=w
 if f!=1 or p in [2,5,31,101]:continue
 h=(-b)%p
 roots=[r for r in range(p) if (r**3-r*r+(2*h-1)*r+h+3)%p==0]
 if len(roots)!=1:continue
 r=roots[0];de=(172-63*h)%p;dr=(3*r*r-2*r+2*h-1)%p
 if not dr or not de:continue
 assert ap%2==0
 def ok(t):
  if t==p:v=-dr*de
  else:
   c=1-2*t;v=-dr*de*(c*c+(r-1)*c+r*r-r+2*h-1)
  return sqsg(v,p)==(p-1 if (ap//2)%2 else 1)
 good=[i for i in range(p+1) if ok(i)]
 print(p,h,ap,len(good),*good)
