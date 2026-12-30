import sympy as S,json
cs=[(37584,51488),(661032,-119016),(958392,-3168936),(-6799032,-7015680),(-17927568,5178816),(-3872448,20069856),(8118144,7324992)]
rows=[]
for p in S.primerange(7,700):
 if p in (13,17) or p%4!=1:continue
 for i in range(p):
  if (i*i+1)%p:continue
  co=[(a+b*i)*pow(2197,-1,p)%p for a,b in cs]
  if not co[-1]:continue
  count=0
  for x in range(p):
   v=0
   for c in co[::-1]:v=(v*x+c)%p
   count+=1 if not v else 2 if pow(v,(p-1)//2,p)==1 else 0
  count+=2 if pow(co[-1],(p-1)//2,p)==1 else 0
  assert (p+1-count)%2==0
  rows.append([int(p),i,(p+1-count)//2])
print(json.dumps(rows,separators=(',',':')))
