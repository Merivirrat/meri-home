"""Exhaust all first lifts (fixed multiplier mod 4) of class representatives."""
from itertools import combinations_with_replacement,combinations
N=4
I=[[int(i==j) for j in range(N)] for i in range(N)]
O=[[0]*2 for _ in range(2)]; I2=[[1,0],[0,1]]
def block(A,B,C,D):return [i+j for i,j in zip(A,B)]+[i+j for i,j in zip(C,D)]
def scale(p,A):return [[p*v for v in row] for row in A]
def mul(A,B):return [[sum(i*j for i,j in zip(a,b))%4 for b in zip(*B)] for a in A]
J=block(O,I2,scale(-1,I2),O); sym=list(combinations_with_replacement(range(N),2))
A=[[0,-1],[1,-1]]; dual=[[-1,-1],[1,0]]
def args(p):
    return [('id',block(I2,O,O,scale(p,I2))),('regular-u',block(I2,[[0,1],[1,0]],O,scale(p,I2))),('two-triples-u',block(I2,I2,O,scale(p,I2))),('double-3',block(A,O,O,scale(p,dual)))]
def ct(g):
    return (sum(g[i][i] for i in range(N))%4, sum(g[i][i]*g[j][j]-g[i][j]*g[j][i] for i,j in combinations(range(N),2))%4)
increments=[]
for mask in range(1024):
    S=[[0]*N for _ in range(N)]
    for i,(j,k) in enumerate(sym):S[j][k]=S[k][j]=(mask>>i)&1
    X=mul(J,S); increments.append([[(I[i][j]+2*X[i][j])%4 for j in range(N)] for i in range(N)])
for p in [1,3]:
    for label,g in args(p):
        assert mul(list(zip(*g)),mul(J,g))==[[p*v%4 for v in row] for row in J]
        R=sorted({ct(mul(g,h)) for h in increments})
        want={'id':[(0,2)],'regular-u':[(0,2)],'two-triples-u':[(0,2),(2,2)],'double-3':[(0,1),(2,3)]}[label]
        assert R==want,(p,label,R)
        print(p,label,1024,R)
