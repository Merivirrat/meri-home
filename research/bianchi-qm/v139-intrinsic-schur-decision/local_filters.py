"""Two classical local obstructions for the full-QM case.
Requires exact D19 raw data (see v137-v138) and its extended CSV.
"""
import ast,csv,sys,math,pathlib,hashlib,collections,sympy as s
raw=pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='7471bdf4e62a258a012d0d99c18905ea3de1d7f5'
rs={r['label']:r for r in csv.DictReader(open(sys.argv[2]))}
seq=[]
for p in s.primerange(2,2000):
    k=int(s.kronecker_symbol(-19,p))
    if k==1:seq.extend([(p,p),(p,p)])
    elif k==0:seq.append((p,p))
    else:seq.append((p*p,p))
seq.sort()
def U(a,q,m):
    x,y=2,a
    for _ in range(2,m+1):x,y=y,a*y-q*x
    return y
def ints(st):return list(map(int,st.split(';')))if st else []
def fmt(ns):return ';'.join(map(str,ns))
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow(['label','bc','cm','gcd_all','after_norm','after_K_splitting','after_good_l_supersingular','after_all'])
c=collections.Counter()
for line in raw.decode().splitlines():
    v=line.split()
    if not v:continue
    try:a=ast.literal_eval(v[-1])
    except:continue
    if not isinstance(a,list)or not all(isinstance(x,int)for x in a):continue
    label='-'.join(v[:3]);r=rs[label];N=int(v[1].split('.')[0]);bc,cm=int(v[5]),int(v[6]);a=a[:100]
    norm=ints(r['after_norm'])
    sf=[ell for ell in norm if s.kronecker_symbol(-19,ell)!=1]
    ss=[ell for ell in sf if all(p!=ell or N%p==0 or U(a[j],q,12)==2*q**6 for j,(q,p)in enumerate(seq[:len(a)]))]
    allf=[ell for ell in ss if ell in ints(r['after_square'])]
    w.writerow([label,bc,cm,r['gcd_all'],fmt(norm),fmt(sf),fmt(ss),fmt(allf)])
    if bc==cm==0 and int(r['gcd_all']):
        for label,cands in [('norm',norm),('nonsplit',sf),('supersingular',ss),('all',allf)]:c[label]+=len(cands)<2
        c['rows']+=1
print(dict(c),file=sys.stderr)
