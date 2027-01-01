"""S-unit/projective Fano incidence tests at fully split good primes."""
from pathlib import Path
import ast
from math import prod
from group import S,matchmaps,pair
D=Path('bianchi-klein-fano-selmer')
B={}
for line in Path('bianchi-mod7-axis-quartic/block-data.gp').read_text().splitlines():
    k,v=line.rstrip(';').split('=',1);B[k]=ast.literal_eval(v)
kn=[ast.literal_eval('['+t+']') for t in (D/'qnorm-kernel.gp').read_text().splitlines()[-1][4:-2].split(';')]
assert len(kn)==18 and len(kn[0])==12
I=[[1-pair(v,w) for v in matchmaps[0]] for w in matchmaps[1]]
assert all(sum(r)==3 for r in I)
def addbasis(B,v):
    while v:
        d=v.bit_length()-1
        if d not in B:B[d]=v;return True
        v^=B[d]
    return False
def mask(v):return sum(a<<j for j,a in enumerate(v))
HH={};RR={};used=0
for line in (D/'qsplit-tests.log').read_text().splitlines():
    if not line.startswith('split '):continue
    p,roots,rows=ast.literal_eval(line[6:]);
    for row in rows:addbasis(HH,mask(row[3]))
    labs=[g for g in B['blockcosets'] if sum(prod(roots[g[j-1]-1] for j in b) for b in B['blockdesign'])%p==B['blockvalue']%p]
    if len(labs)!=1:continue
    beta=[roots[j-1] for j in labs[0]]
    q=prod(beta[j]-beta[i] for i in range(8) for j in range(i+1,8))*pow(B['blockdiscroot'],-1,p)%p
    V={r[2]:r[3] for r in rows if r[1]==q}
    vals=[sum(beta[a]*beta[b] for a,b in m)%p for m in S[0]]
    if len(set(vals))!=7 or len(V)!=7:continue
    assert set(vals)==set(V)
    A=[V[v] for v in vals]
    for r in I:
        w=[sum(r[i]*A[i][j] for i in range(7))%2 for j in range(18)]
        z=mask([sum(w[j]*kn[j][h] for j in range(18))%2 for h in range(12)])
        if addbasis(RR,z):print('independent incidence row',p,'rank',len(RR))
    for h in range(12):assert sum(A[i][j]*kn[j][h] for i in range(7) for j in range(18))%2==0
    used+=1
print('unit independence rank',len(HH),'incidence rank',len(RR),'global norm kernel dim',12,'remaining upper dimension',12-len(RR),'accepted split primes',used)
assert len(RR)>=5
print('PASS finite split Frobenii upper-bound incidence kernel')
# Enumerate remaining twelve-dimensional norm-kernel coefficient masks.
left=[a for a in range(1<<12) if all((a&b).bit_count()%2==0 for b in RR.values())]
assert len(left)==1<<(12-len(RR))
full=[[sum(kn[j][h]*(a>>h&1) for h in range(12))%2 for j in range(18)] for a in left]
(D/'qleft.gp').write_text('LEFT='+str(full)+';\n')
