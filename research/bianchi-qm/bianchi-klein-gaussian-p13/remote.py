from km import *
assert R==p
N={(17,13):4914,(5,2):156}[p,ip]
assert N%13==0 and N%169!=0
M=N//13
A,B=times(G0,M),times(G1,M)
assert zero(times(A,13)) and zero(times(B,13))
bad=add(times(A,3),B)
pts=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
pts=sorted({normpoint(PP) for PP in pts if evalpoly(PP)==0})
sel=[]
for Q0 in pts:
 h=times(sub(wpoint(Q0),WP),M)
 if zero(sub(h,bad)):sel.append(Q0)
print('remote prime',p,'i=',ip,'points',len(pts),'compatible with (3,1)',sel)
