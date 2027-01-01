import hashlib,re,math,json
from pathlib import Path
import sympy as S
# exact source files from previous pinned audit
SRC={-15:('15','1000','e08575f2889fd313554edc7dd6e69efe634b9bda'),-20:('5','1000','f8b3125c19d9d3627dd82d77d03f4124bdd5920d'),-23:('23','3000','d3a38fe5298568b1457731757ad32ec07ce7ef08'),-24:('6','1000','c5d811d83ef42581aa6201491247eb3deb7a8d14'),-31:('31','5120','e8184ca38685d359c49a0d0cbdd11a3147bdd66e'),-35:('35','1000','439f4126db1615338fc04fe402828c0783eb3cb9'),-39:('39','1000','6ad043770d2ad0951b5a05b6ca1eec8834f68572'),-40:('10','1000','4ac1e5c356db780b28d64dcfcc2f396955f353ac'),-47:('47','1000','5635c48a320f94d0009a85efa3f61f1c8c52b984'),-51:('51','1000','6eea9b9d4041d00f8d93ae7a99ba75ffc2fbfe3b')}
def coeffs(s):
    assert re.fullmatch(r'[-+0-9a]+',s)
    u=v=0
    for z in re.findall(r'[-+]?[0-9]*a|[-+]?[0-9]+',s):
        if z.endswith('a'):
            t=z[:-1];v+=int(t) if t not in ('','+','-') else (-1 if t=='-' else 1)
        else:u+=int(z)
    assert u or v
    return u,v

def local_factor(N,G,D):
    B=1 if D%4 else 0
    C=(1-D)//4 if B else -D//4
    out=[]
    for p,e in S.factorint(N).items():
        p=int(p);e=int(e)
        sym=int(S.kronecker_symbol(D,p))
        if sym==-1:
            assert e%2==0
            assert min(min(_val(u,p),_val(v,p)) for u,v in G)==e//2
            out.append((p,2,0,e//2))
        elif sym==0:
            out.append((p,1,0,e))
        else:
            roots=[a for a in range(p) if (a*a-B*a+C)%p==0]
            assert len(roots)==2
            for r in roots:
                # exact Hensel lift to p^e, valuations min(e+1) iff needed
                pm=p
                for i in range(1,e+1):
                    z=((r*r-B*r+C)//pm)%p
                    r+=((-z*pow(2*r-B,-1,p))%p)*pm
                    pm*=p
                m=min(_val(u+v*r,p) for u,v in G)
                if m:out.append((p,1,r%p,m))
            assert sum(w[3] for w in out if w[0]==p)==e
    return out
def _val(x,p):
    if not x:return 1000
    n=0
    while x%p==0:n+=1;x//=p
    return n
tot=[0,0,0,0,0,0]
for D,(slug,end,sha) in SRC.items():
    b=(Path('bianchi-source-Arai/private')/f'newforms.{slug}.1-{end}').read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    res=[];rows=old=new=tame=high=0
    for line in b.decode().splitlines():
        w=line.split()
        if w[-2]!='x' or w[5]!='0' or w[6]!='0':continue
        assert w[4]=='2'
        lab='-'.join(w[:3]);N=int(w[1].split('.')[0])
        G=[coeffs(z) for z in w[3][1:-1].split(',')]
        F=local_factor(N,G,D)
        assert math.prod(p**(f*e) for p,f,r,e in F)==N
        a=any(e==1 for e in S.factorint(N).values())
        c=any(e==1 for p,f,r,e in F)
        assert not a or c
        d=any(p>=5 and e!=2 for p,f,r,e in F)
        rows+=1;old+=a;new+=c;tame+=c or d;high+=d and not c
        if c and not a:res.append([lab,F])
    print(D,rows,old,new,new-old,tame,high,'additional digest',hashlib.sha256(json.dumps(res,separators=(',',':')).encode()).hexdigest())
    tot=[x+y for x,y in zip(tot,[rows,old,new,new-old,tame,high])]
print('TOTAL',tot)
