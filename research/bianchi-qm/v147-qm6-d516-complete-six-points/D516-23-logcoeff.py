"""Derive the exact mod-23 free coefficient constraints, not hard-coded guesses."""
from pathlib import Path
from ast import literal_eval
import re,json
base=Path(__file__).parent
p=23
log=(base/'chabautyD516-sieve23.log').read_text()
B=literal_eval(re.search(r'global normalized log columns (\[\[.*?\]\]) H=',log).group(1))
cols=[B[1][:3],B[2][:3]]
assert cols==[[21,11,14],[14,11,7]]
assert any((cols[0][i]*cols[1][j]-cols[0][j]*cols[1][i])%p for i in range(3) for j in range(i))
# Retrieve the unique offsets from the restriction-of-scalars product test,
# and use the trace/anti-trace condition only on diagonal pairs.
oldrows={}
for line in (base/'D516-coeff-23.txt').read_text().splitlines():
    if line.startswith('SIEVEROW '):
        A,Bb,offset,su,di=literal_eval(line[9:])
        if A==Bb:oldrows[tuple(A)]=offset
diag={}
for l in log.splitlines():
    m=re.search(r'disc 1 (\[1, (5|16), \d+\]).*intercept=(\[.*?\]) deriv=(\[.*?\])',l)
    if not m:continue
    key=tuple(literal_eval(m.group(1)));a=literal_eval(m.group(3));d=literal_eval(m.group(4))
    assert key in oldrows and oldrows[key][0]==oldrows[key][1]
    k=oldrows[key][0]
    vv=[(a[i]+k*d[i])%p for i in range(3)]
    sols=[(i,j)for i in range(p)for j in range(p)if all((i*cols[0][n]+j*cols[1][n]-vv[n])%p==0 for n in range(3))]
    assert len(sols)==1
    diag[key]=sols[0];print(key,"offset",k,"log vector",vv,"coefficients",sols[0])
assert diag=={(1,5,2):(17,15),(1,5,21):(6,8),(1,16,2):(1,22),(1,16,21):(22,1)}
(base/'D516-coeff23.json').write_text(json.dumps([[list(k),list(v)] for k,v in sorted(diag.items())]))
