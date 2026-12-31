"""Trace of a 3-cycle times the oriented 4-Kummer matrix in genus 2."""
from itertools import combinations
edges=list(combinations(range(5),2))
J=[[int(i!=j) for j in range(4)] for i in range(4)]
e=[[int(i==j) for i in range(4)] for j in range(4)]+[[1]*4,[0]*4]
R=[1,2,0,4,5,3]
H=[[(e[R[j]][i]^e[R[5]][i]) for j in range(4)] for i in range(4)]
def mul(A,B):return [[sum(i*j for i,j in zip(a,b))%2 for b in zip(*B)] for a in A]
def tr(A):return sum(A[i][i] for i in range(4))%2
for mask in range(2048):
    t=mask>>10; k={edge:(mask>>b)&1 for b,edge in enumerate(edges)}
    def oriented(i,j):return k[min(i,j),max(i,j)]^(t if i>j else 0)
    B=[[oriented(i,j) if i!=j else sum(oriented(i,k) for k in range(5) if k!=i)%2 for j in range(4)] for i in range(4)]
    N=mul(J,list(zip(*B)))
    assert tr(mul(H,N))==t^k[0,1]^k[0,2]^k[1,2]^k[3,4]
print('PASS all 2048 oriented edge/multiplier choices')
