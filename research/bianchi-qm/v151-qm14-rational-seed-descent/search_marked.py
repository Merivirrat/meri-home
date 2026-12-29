import math,sys,json
from fractions import Fraction
D=1187
Amax=int(sys.argv[1]) if len(sys.argv)>1 else 300
Cmax=int(sys.argv[2]) if len(sys.argv)>2 else 30
# j=(a+b*w)/c, w²=-1187, mod signs and conjugation
pairs=[]
n=0
for c in range(1,Cmax+1):
  c2=c*c; c4=c2*c2
  for a in range(Amax+1):
    for b in range(Amax+1):
      if a==b==0 or math.gcd(math.gcd(a,b),c)>1:continue
      n+=1
      x=a*a-D*b*b; y=2*a*b
      A=-16*(x*x-D*y*y)+13*c2*x-8*c4
      B=-32*x*y+13*c2*y
      # squared norm of possible root
      nn=A*A+D*B*B; r=math.isqrt(nn)
      if r*r!=nn:continue
      def square_rat(n,d):
        if n<0:return False
        g=math.gcd(n,d); n//=g;d//=g
        x=math.isqrt(n); y=math.isqrt(d)
        return x*x==n and y*y==d
      if not square_rat(A+r,2):continue
      if not square_rat(r-A,2*D):continue
      pairs.append((a,b,c))
  if c%5==0:print(c,n,len(pairs),flush=True)
print('tested',n,'marked square candidates',pairs)
open('marked_candidates.json','w').write(json.dumps(pairs))
