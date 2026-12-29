import math,json,sympy as s
models={
109:[[6601996184,-1520088296],[16451225616,-1870559904],[31111425660,383495460],[5023587520,1568183120],[-4235256690,299830110],[-625160004,-51831624],[26351339,-4068491]],
989:[[-6556343472,-1088017952],[20877924312,-853526688],[15338716470,-28163730],[3843222390,107523640],[-114287355,32624445],[-117785178,3080322],[-11629737,-290817]]
}
X=s.symbols('X')
for D,cs in models.items():
 print("FIELD",D)
 fields=set()
 for p in s.primerange(5,100):
  if p in (7,) or s.kronecker_symbol(-D,p)!=1:continue
  leg=lambda x:0 if x%p==0 else (1 if pow(x%p,(p-1)//2,p)==1 else -1)
  n=next(i for i in range(2,p) if leg(i)==-1)
  for r in range(p):
   if (r*r+D)%p:continue
   co=[(a+b*r)%p for a,b in cs]
   while co and not co[-1]:co.pop()
   if len(co) not in (6,7):continue
   f=s.Poly(sum(int(x)*X**k for k,x in enumerate(co)),X,modulus=p)
   if s.gcd(f,f.diff()).degree():continue
   def ev(a,b):
    x=y=0
    for c in co[::-1]:
     x,y=(x*a+y*b*n+c)%p,(x*b+y*a)%p
    return x,y
   N1=p+sum(leg(ev(a,0)[0]) for a in range(p))
   N2=p*p+sum(leg(x*x-n*y*y) for a in range(p) for b in range(p) for x,y in [ev(a,b)])
   if len(co)==7:N1+=1+leg(co[-1]);N2+=2
   else:N1+=1;N2+=1
   A=p+1-N1;B=(A*A-(p*p+1-N2))//2
   if A%2 or B!=(A//2)**2+2*p:print("NOT SQUARE",p,r,N1,N2,A,B);continue
   a=A//2;d=a*a-4*p
   sq=-1
   for v,e in s.factorint(-d).items():sq*=v**(e%2)
   ordflag=a%p!=0
   print("p",p,"w",r,"N1",N1,"N2",N2,"a",a,"ordinary",ordflag,"Frob field",sq)
   if ordflag:fields.add(sq)
  if len(fields)>=3:break
 assert len(fields)>=2,fields
