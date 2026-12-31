from itertools import product
def mul(a,b):
 x,y=a; u,v=b
 return x*u-y*v, x*v+y*u+y*v
def powr(a,n):
 b=(1,0)
 for _ in range(n):b=mul(a,b)
 return b
primes=[(-1,3),(-1,6),(-5,3),(4,3)]
assert [a*a+a*b+b*b for a,b in primes]==[7,31,19,37]
forms=[]
for j,k,e,*v in product(range(3),range(2),[0,2],*([range(3)]*4)):
 mu=mul(powr((0,1),j),mul((2**k,0),powr((-1,2),e)))
 for pi,vv in zip(primes,v):mu=mul(mu,powr(pi,vv))
 a,b=mu
 # w^2=w-1, w^3=-1
 coeffs=[b,3*(a+b),3*a,-b]
 forms.append((j,k,e,*v,a,b,*coeffs))
print('total',len(forms))
for m in [4,9,7,13,19,31,37,61,73,109]:
 # cubic possible residues
 cubes={powr((u,v),3) for u in range(m) for v in range(m)}
 cubes={(u%m,v%m) for u,v in cubes}
 residues={(a,b) for a,b in product(range(m),repeat=2) if any((a*v+b*(u+v)-6)%m==0 for u,v in cubes)}
 forms=[f for f in forms if (f[7]%m,f[8]%m) in residues]
 print(m,len(forms))
# further filter redundant forms by exact coeffs
with open('forms.gp','w') as out: out.write('L='+str([list(f) for f in forms])+';\n')
