import sympy as S, pathlib,csv
here=pathlib.Path(__file__).resolve().parent
p=137;d=3
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
def chi(x):return 0 if x%p==0 else 1 if pow(x%p,(p-1)//2,p)==1 else -1
tr=[]
for a in [12,126]:
 assert (a*a-a+5)%p==0
 w=2*a-1;c=[2*(i+j*w)%p for i,j in pairs]
 x=S.symbols('x')
 f=S.Poly.from_list(c[::-1],x,modulus=p);assert f.degree()==6 and S.gcd(f,f.diff()).degree()==0
 n=p+1+sum(chi(sum(v*x**i for i,v in enumerate(c)))for x in range(p))+chi(c[-1])
 tr.append((p+1-n)//2)
 print(a,n,tr[-1])
u,v=tr;t=u*v;e2=p*(u*u+v*v)-2*p*p;t2=t*t-2*e2
assert (t,e2,t2)==(-256,32606,324)
print('target',t,e2,t2,S.factor(x**4-t*x**3+e2*x*x-p*p*t*x+p**4))
a,b,c,e=S.symbols('u0 u1 v0 v1')
f=(e+1)**2*a*a+2*a*c*((e-1)-b*(e+1))+(b-1)**2*c*c+4*d*(b*(e+1)-e)
g=a*c-d*(b*e+1)
variables=(a,b,c,e)
df=[S.diff(f,x)for x in variables];dg=[S.diff(g,x)for x in variables]
minors=[S.expand(df[i]*dg[j]-df[j]*dg[i])for i in range(4)for j in range(i+1,4)]
cnt=0
for row in csv.DictReader((here/'hits137.csv').open()):
 m=dict(zip(variables,[int(row[k])for k in ['u0','u1','v0','v1']]))
 assert int(f.subs(m))%p==0 and int(g.subs(m))%p==0
 if any(int(z.subs(m))%p for z in minors):cnt+=1
print('smooth among first-trace hits',cnt)
