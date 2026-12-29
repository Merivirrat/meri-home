"""Full level-two mod4 trace check for known D91 j=1/4, rational polynomial.
Input pinned newforms.91.1-1000 blob 129388449d472d06098081d04ecf96175c00d78b.
"""
import ast,collections,csv,hashlib,pathlib,sys,sympy as s
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='129388449d472d06098081d04ecf96175c00d78b'
targets={}
for ln in raw.decode().splitlines():
    v=ln.split()
    if v[:3] in [['2.0.91.1','784.1','b'],['2.0.91.1','784.1','c']]:targets[v[2]]=ast.literal_eval(v[-1])
assert len(targets)==2
seq=[]
for p in s.primerange(2,2000):
    k=int(s.kronecker_symbol(-91,p))
    if k==1:seq.extend([(p,p,1),(p,p,1)])
    elif k==0:seq.append((p,p,0))
    else:seq.append((p*p,p,-1))
seq.sort()
X=s.Symbol('x');w=csv.writer(sys.stdout,lineterminator='\n');w.writerow(['label','p','q','trace','degrees_over_Fp','split_at_v','trace_ind','status'])
ct=collections.Counter()
for lab,ts in targets.items():
    for (q,p,k),a in zip(seq,ts[:100]):
        if p in (2,7,13):continue
        p0=s.Poly(X**4+2*pow(4,-1,p)*X-pow(4,-1,p),X,modulus=p)
        terms=s.factor_list(p0)[1]
        assert all(m==1 for f,m in terms)
        deg=sorted(f.degree() for f,m in terms)
        fs=1 if k>=0 else 2
        split=all(fs%d==0 for d in deg);ind=(1-a+q)%4==0
        assert split==ind,(lab,p,q,a,deg)
        ct['verified']+=1;ct['split']+=split
        w.writerow([lab,p,q,a,';'.join(map(str,deg)),int(split),int(ind),'pass'])
print(dict(ct),file=sys.stderr)
