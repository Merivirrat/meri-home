"""Full mod2 quartic/trace mod4 checks for v63/v64 discriminant14 controls."""
import ast,collections,csv,hashlib,pathlib,sys,sympy as s
spec=[(212,-4,"77be4449c9ae70d0578a8ba692db39aa9dc922a6",sys.argv[1]),(1187,-9,"51cf31e11575bf7a2a37853cab87f815ffa66f92",sys.argv[2])]
X=s.symbols('x');ct=collections.Counter();out=csv.writer(sys.stdout,lineterminator='\n');out.writerow(['label','p','q','trace','degrees_Fp','quartic_splits','trace_splits','status'])
for D,t,sha,path in spec:
 raw=pathlib.Path(path).read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==sha
 seq=[]
 for p in s.primerange(2,2000):
  k=int(s.kronecker_symbol(-D,p))
  if k==1:seq.extend([(p,p,k),(p,p,k)])
  elif k==0:seq.append((p,p,k))
  else:seq.append((p*p,p,k))
 seq.sort()
 for ln in raw.decode().splitlines():
  v=ln.split()
  if not v or v[1]not in ('9.1','9.3'):continue
  a=ast.literal_eval(v[-1]);lab='-'.join(v[:3])
  for (q,p,k),tr in zip(seq,a):
   if p in (2,3) or (16*t*(16*t*t+13*t+8))%p==0:continue
   f=s.Poly(X**4+2*X**3+2*X**2+t,X,modulus=p);factors=s.factor_list(f)[1]
   assert all(m==1 for g,m in factors)
   deg=sorted(g.degree()for g,m in factors)
   fs=1 if k>=0 else 2
   split=all(fs%d==0 for d in deg);ind=(1-tr+q)%4==0
   assert split==ind,(lab,p,q,tr,deg)
   ct[D]+=1;ct['split']+=split
   out.writerow([lab,p,q,tr,';'.join(map(str,deg)),int(split),int(ind),'pass'])
print(dict(ct),file=sys.stderr)
