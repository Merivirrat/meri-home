import sympy as s, pathlib, ast
models={
109:[[6601996184,-1520088296],[16451225616,-1870559904],[31111425660,383495460],[5023587520,1568183120],[-4235256690,299830110],[-625160004,-51831624],[26351339,-4068491]],
989:[[-6556343472,-1088017952],[20877924312,-853526688],[15338716470,-28163730],[3843222390,107523640],[-114287355,32624445],[-117785178,3080322],[-11629737,-290817]]}
tables={}
D=None
for line in pathlib.Path(__file__).with_name("minimize.log").read_text().splitlines():
 if line.startswith("TABLE D="):D=int(line.split()[1].split("=")[1]);tables[D]={}
 elif D and line.startswith("["):
  r=ast.literal_eval(line); tables[D][(r[0],r[4])]=r
for D,co in models.items():
 print("D",D)
 for p in s.primerange(7,80):
  if (D==989 and p==7) or int(s.kronecker_symbol(-D,p))!=-1:continue
  ns=-D%p
  # Direct squares enumeration (unlike the earlier norm method).
  mul=lambda a,b:((a[0]*b[0]+ns*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
  square={mul((x,y),(x,y)) for x in range(p) for y in range(p)}
  coeff=[(a%p,b%p) for a,b in co]
  n=0
  for x in range(p):
   for y in range(p):
    f=(0,0)
    for c in coeff[::-1]:
     u,v=mul(f,(x,y));f=((u+c[0])%p,(v+c[1])%p)
    n+=1 if f==(0,0) else 2 if f in square else 0
  leading=coeff[-1]
  if leading==(0,0):
   assert coeff[-2]!=(0,0);n+=1
  else:n+=2 if leading in square else 0
  a=(p*p+1-n)//2;assert 2*a==p*p+1-n
  _,_,_,_,_,order,i,_,_=tables[D][(p,-1)]
  # η(P) = ζ_order^i. At inert rational p these values happen to be ±1 or ±i.
  eta=s.expand_complex(s.exp(2*s.pi*s.I*s.Rational(i,order))).simplify()
  if D==109: eps=s.I**(s.discrete_log(109,p%109,6)%4)*s.kronecker_symbol(-436,p)
  else: eps=s.kronecker_symbol(92,p)
  bs=s.simplify(a/eta+2*p*eps)
  print(f"p={p} N={n} a={a} eta={eta} epsilon={eps} b_p²={bs}")
