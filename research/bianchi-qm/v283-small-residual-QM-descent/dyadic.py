"""Dyadic determinant refinement for 2-unramified quaternion algebras."""
import csv
from collections import Counter
# F_2² squareclasses of (Z/8)^*, basis 3,5; identify 7=3*5.
b={1:0,3:1,5:2,7:3}
counts=Counter()
allsep=[]
with open('legendre-separators.csv') as f:
    for row in csv.DictReader(f):
        D=int(row['D']);P=list(map(int,row['ramified_primes'].split()))
        if D%2==0: continue
        V={1}
        for p in P:V|={v*p%8 for v in V}
        rank=(len(V)).bit_length()-1
        counts[rank]+=1
        if len(V)==2**len(P):allsep.append(D)
        divisors=[d for d in range(1,D+1) if D%d==0]
        assert len({d%8 for d in divisors})==len(V)
print("odd D",sum(counts.values()),"dyadic determinant ranks",dict(sorted(counts.items())))
print("sole mod-8 determinant separator",len(allsep),allsep)
