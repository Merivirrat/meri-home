import csv,subprocess,sys
p=59;M=p**3
def dec(x):return x%p,x//p
def enc(a,b):return (a%p)+p*(b%p)
def mul(x,y):a,b=dec(x);c,d=dec(y);return enc(a*c-19*b*d,a*d+b*c)
def norm(x):a,b=dec(x);return (a*a+19*b*b)%p
def inv(x):a,b=dec(x);n=pow(norm(x),-1,p);return enc(n*a,-n*b)
def conj(x):a,b=dec(x);return enc(a,-b)
def key(row):
    z,*xs=row
    return min(tuple([z]+xs[i:]+xs[:i]) for i in range(3))
seen=set();prior=set(tuple(map(int,l.split()[:2])) for l in open('bianchi-v98/screen.log') if l.strip())
for r in csv.DictReader(open('bianchi-v98/candidates.csv')):
    if (int(r['m']),int(r['q'])) in prior:continue
    x=[int(r['x'+str(i)]) for i in range(3)];z=int(r['z'])
    v=key([z]+x)
    # For distinct states, actual A and C (computed from B witness).
    if v in seen:continue
    seen.add(v)
    b=[int(r['B'+str(i)]) for i in range(3)];a=[mul(y,y) for y in b]
    c=[mul(x[i],inv(a[(i+1)%3])) for i in range(3)]
    lines=[a[0],1,c[0],1,c[2],a[2],c[1],a[1],1]
    out=subprocess.check_output(['/tmp/cartier-args-v98']+list(map(str,lines)),text=True)
    line=out.splitlines()[-1].split(': ')[-1].split();v0,v1=map(int,line)
    assert v1==0
    # q² divisible p³, so S2 and t2 have same residue, regardless of conic signs.
    good=v0==197814
    print(r['m'],r['q'],z,x,a,c,r['t'],v0,'MATCH' if good else 'reject',flush=True)
