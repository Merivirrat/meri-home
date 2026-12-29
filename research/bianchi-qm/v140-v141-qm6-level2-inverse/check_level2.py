"""Independent Frobenius split-field control of QM6 quartic and mod4 trace test.
Pinned D19 input as in v138; HNF b ascending on split primes.
"""
import sys,pathlib,hashlib,ast,csv,collections,sympy as s
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7471bdf4e62a258a012d0d99c18905ea3de1d7f5'
rows={}
for line in raw.decode().splitlines():
    v=line.split()
    if v[:3] in [['2.0.19.1','1849.1','a'],['2.0.19.1','1849.3','a']]:
        rows[v[1]]=ast.literal_eval(v[-1])
assert len(rows)==2
seq=[]
for p in s.primerange(2,2000):
    k=int(s.kronecker_symbol(-19,p))
    if k==1:
        rs=[a for a in range(p)if (a*a-a+5)%p==0]
        assert len(rs)==2
        for a in sorted(rs,key=lambda x:(-x)%p):
            seq.append((p,p,k,a))
    elif k==0:seq.append((p,p,k,pow(2,-1,p)))
    else:seq.append((p*p,p,k,None))
seq.sort(key=lambda x:x[0])
def add(x,y,p):return ((x[0]+y[0])%p,(x[1]+y[1])%p)
def mul(x,y,p):return ((x[0]*y[0]-19*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
def sc(x,n,p):return ((n*x[0])%p,(n*x[1])%p)
def ev4(x,j,p):return add(mul(mul(x,x,p),mul(x,x,p),p),add(sc(mul(j,x,p),2,p),sc(j,-1,p),p),p)
def roots_count(j,p,field2):
    return sum(ev4((x,y),j,p)==(0,0)for x in range(p)for y in range(p if field2 else 1))
counts=collections.Counter()
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow(['level','p','q','a_root','trace','j_real','j_w','roots','trace_splits','quartic_splits','status'])
for lab,traces in rows.items():
    sign=1 if lab=='1849.1' else -1
    for (q,p,k,a),tr in zip(seq,traces):
        if p in (2,3,43):continue
        d=pow(1849,-1,p)
        if k==-1:j=((-787*d)%p,(sign*168*d)%p)
        else:j=(((-787+sign*168*(2*a-1))*d)%p,0)
        if j==(0,0)or add(sc(j,27,p),(16%p,0),p)==(0,0):
            counts['skipped_nbhd_branch']+=1;continue
        disc=sc(mul(mul(j,mul(j,j,p),p),add(sc(j,27,p),(16%p,0),p),p),-16,p)
        assert disc!=(0,0)
        n=roots_count(j,p,k==-1)
        split1=(1-tr+q)%4==0
        split2=n==4
        assert split1==split2,(lab,p,k,a,tr,j,n)
        assert n in (0,1,4),(lab,p,k,a,tr,n)
        counts['verified']+=1;counts['split']+=split2;counts[f'roots{n}']+=1;counts['inert' if k==-1 else 'degree1']+=1
        w.writerow([lab,p,q,a,tr,*j,n,int(split1),int(split2),'pass'])
print(dict(counts),file=sys.stderr)
