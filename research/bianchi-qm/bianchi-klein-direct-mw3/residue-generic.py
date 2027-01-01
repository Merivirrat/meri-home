from km import *
assert R==p
N={3:28,5:156,11:1400,17:4914,19:7240,29:28672,31:29792,37:58608,41:68922,43:79688,47:106080,53:148288,59:216000,61:230764}[p]
# known saturation primes: 2,7,13. Kill all other primary parts.
mult=N
for l in [2,3,5,7,13]:
 while mult%l==0:mult//=l

def eq(A,Bneg):
 W=prodspace(A,Bneg,T[2,2]);assert W.shape[1]==14
 return primker(conditions(S[2],I2,W,T[2,2],True))
H=[times(G0,mult),times(G1,mult)]
L=[W0]
for h in H:
 U=[W0];v=h
 for j in range(1,N//mult):
  if zero(v):break
  U.append(v);v=add(v,h)
 assert zero(v)
 print('saturated-primary generator order',len(U),flush=True)
 NN=[neg(a) for a in L]
 U2=[];v=h
 # coset reps of cyclic subgroup modulo current subgroup
 U2=[W0]
 for a in U[1:]:
  if any(eq(a,n) for n in NN):break
  U2.append(a)
 L=[add(a,b) for a in L for b in U2]
print('saturated-primary image size',len(L),'multiplier',mult,flush=True)
NN=[neg(c) for c in L]
pts=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
pts=sorted(set(normpoint(P) for P in pts if evalpoly(P)==0))
passpts=[]
for Q0 in pts:
 WQ=wpoint(Q0);h=times(sub(WQ,WP),mult);ok=any(eq(h,n) for n in NN)
 print('residue disk',Q0,'compatible',ok,flush=True)
 if ok:passpts.append(Q0)
print('PASS exact saturated-primary residue sieve',passpts,flush=True)
