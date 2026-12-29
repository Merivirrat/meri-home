"""Combined split/inert/ramified U12/U24, norm-one & local Schur tests."""
import pathlib,json,math,ast,sympy as s
here=pathlib.Path(__file__).resolve().parent
data=json.loads((here/'catalog-input.json').read_text());data.update(json.loads((here/'catalog-19-range.json').read_text()))
def primes(D,n):
 seq=[]
 for p in s.primerange(2,10000):
  c=s.kronecker_symbol(-D,p)
  if c==1:seq.extend([(p,p,1),(p,p,1)])
  elif c==0:seq.append((p,p,0))
  else:seq.append((p*p,p,-1))
 return sorted(seq)[:n]
def U(a,p,n):
 x,y=2,a
 for _ in range(2,n+1):x,y=y,a*y-p*x
 return y if n else x
def is_square(d,l):
 if not d:return False
 v=0
 while d%l==0:d//=l;v+=1
 if v%2:return False
 return d%8==1 if l==2 else s.legendre_symbol(d%l,l)==1
records=[]
for name,txt in data.items():
 for ln in txt.splitlines():
  if not ln:continue
  v=ln.split()
  try:a=ast.literal_eval(v[-1]);D=int(v[0].split('.')[2]);N=int(v[1].split('.')[0]);bc=int(v[5]);cm=int(v[6])
  except:continue
  if not isinstance(a,list) or not all(isinstance(x,int)for x in a):continue
  seq=primes(D,len(a));g=gs=0;tests=[]
  for j,(n,p,k)in enumerate(seq):
   if N%p==0:continue
   assert a[j]**2<=4*n
   if k==1 and j+1<len(a) and seq[j+1]==seq[j]and(j==0 or seq[j-1]!=seq[j]):
    d=U(a[j],p,12)-U(a[j+1],p,12);gs=math.gcd(gs,p*d);tests.append((k,p,n,a[j],a[j+1]))
   elif k==-1:d=U(a[j],n,12)-2*p**12;tests.append((k,p,n,a[j],None))
   elif k==0:d=U(a[j],p,24)-2*p**12;tests.append((k,p,n,a[j],None))
   else:continue
   g=math.gcd(g,p*d)
  def normpass(l):
   m=math.gcd(l+1,12)
   for k,p,n,u,v0 in tests:
    if p==l:continue
    d=U(u,p,m)-U(v0,p,m)if k==1 else U(u,n,m)-2*p**m if k==-1 else U(u,p,2*m)-2*p**m
    if d%l:return False
   return True
  f=list(s.factorint(g))if g else []
  f1=[l for l in f if normpass(l)]
  f2=[l for l in f1 if all(N%p==0 or p==l or not is_square(a[j]**2-4*n,l)for j,(n,p,k)in enumerate(seq))]
  records.append({'label':'-'.join(v[:3]),'bc':bc,'cm':cm,'gcd':g,'gcdSplit':gs,'factors':f,'afterNorm':f1,'afterSquare':f2})
print('records',len(records),'gcd0',sum(not r['gcd']for r in records),'finite but survives all full division tests',sum(len(r['afterSquare'])>=2 for r in records))
for r in records:
 if len(r['afterSquare'])>=2:print(r)
(here/'extended-results.json').write_text(json.dumps(records,indent=2)+'\n')
