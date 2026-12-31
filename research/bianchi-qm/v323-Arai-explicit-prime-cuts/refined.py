from itertools import combinations
import ast
def kr(a,p):
 if p==2:return 0 if a%2==0 else 1 if a%8 in (1,7) else -1
 c=pow(a%p,(p-1)//2,p);return 0 if not c else 1 if c==1 else -1
import sympy as S
sur={}
for l in open('Nprime-strong.log'):
 D=int(l.split()[1]);a=l.split('strong Nprime ')[1].split(' total cut ')[0];sur[D]=ast.literal_eval(a)
for l in open('arai.log'):
 if not l.startswith('["result"'):continue
 r=ast.literal_eval(l);D=r[1];_,_,_,_,_,A1,A2,A3,_=r
 B=set(S.factorint(abs(D)))|{2,3,5,7}|set(A1)|{p for p in A2 if p%3==1}|{p for p in A3 if p%4==1}|set(sur[D])
 B=sorted(p for p in B if kr(D,p)!=1)
 rad=abs(D)//4 if D%4==0 else abs(D)
 R=list(S.factorint(rad))
 uncond=len(R)%2==0
 if uncond: assert all(p <= 4*max(R) for p in sur[D])
 nd=2**(len(B)-1)-1
 print(D,'unconditional' if uncond else 'ERH conditional',B,'max candidates',nd)
