import ast,json,hashlib
from pathlib import Path
# independent from sympy and from sieve.py's norm computation
orders=dict(ast.literal_eval(l) for l in Path('norms.log').read_text().splitlines())
def local(n,p):
 if n==0:return False
 z=0
 while n%p==0:z^=1;n//=p
 return not z and (n%8==1 if p==2 else n%p in {a*a%p for a in range(1,p)})
cfg=[(-15,'15.1-1000',[3,5,7,11,13]),(-20,'5.1-1000',[2,5,11,13,17,19,31,71]),(-23,'23.1-3000',[5,7,11,17,23]),(-24,'6.1-1000',[2,3,13,17,19,23,47,71]),(-31,'31.1-5120',[3,11,13,17,23,31]),(-35,'35.1-1000',[2,5,7,19,31,107]),(-39,'39.1-1000',[3,7,13,17,19,23]),(-40,'10.1-1000',[2,3,5,17,29,71]),(-47,'47.1-1000',[5,11,23,47]),(-51,'51.1-1000',[2,3,7,17,47])]
for D,filename,P in cfg:
 n=0
 for l in (Path('private')/('newforms.'+filename)).read_text().splitlines():
    w=l.split()
    if w[-2]!='x' or w[5:7]!=['0','0']:continue
    a=json.loads(w[-1]);N=int(w[1].split('.')[0]);n+=1
    rem=set(P)
    for t,(q,p) in zip(a,orders[D]):
        if N%p==0:continue
        rem={ell for ell in rem if ell==p or not local(t*t-4*q,ell)}
    assert len(rem)<2, (w[:3],rem)
 print('independent PASS',D,n)
