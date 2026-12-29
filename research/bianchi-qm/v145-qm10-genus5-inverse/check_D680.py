"""Mod4 full-level2 quartic splitting controls on known v62 QM10 labels."""
import ast,csv,collections,hashlib,pathlib,sys,sympy as s
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='11aa30de574d5e41e5096e67032809283487a335'
seq=[]
for p in s.primerange(2,2000):
    k=int(s.kronecker_symbol(-680,p))
    if k==1:seq.extend([(p,p,k),(p,p,k)])
    elif k==0:seq.append((p,p,k))
    else:seq.append((p*p,p,k))
seq.sort()
X=s.Symbol('x');out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow(['label','p','q','trace','degrees_over_Fp','quartic_split','trace_split','status'])
cnt=collections.Counter()
for ln in raw.decode().splitlines():
    v=ln.split()
    if v[:2] not in [['2.0.680.1','9.1'],['2.0.680.1','9.3']]:continue
    traces=ast.literal_eval(v[-1]);lab='-'.join(v[:3])
    for (q,p,k),a in zip(seq,traces):
        if p in (2,3,5,13,17):continue
        t=2197*pow(36,-1,p)%p
        if t in (0,2%p,27%p):continue
        f=s.Poly(t*(X-1)**2*(X*X-6*X+1)+32*X**3,X,modulus=p)
        factors=s.factor_list(f)[1]
        assert all(m==1 for g,m in factors)
        deg=sorted(g.degree()for g,m in factors)
        fs=1 if k>=0 else 2
        split=all(fs%d==0 for d in deg);ind=(1-a+q)%4==0
        assert split==ind,(lab,p,q,a,deg)
        cnt['verified']+=1;cnt['split']+=split
        out.writerow([lab,p,q,a,';'.join(map(str,deg)),int(split),int(ind),'pass'])
print(dict(cnt),file=sys.stderr)
