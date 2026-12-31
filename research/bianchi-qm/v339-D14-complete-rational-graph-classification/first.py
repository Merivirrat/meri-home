from km import *
assert R==9
T=[]
for a in [A,B,P]:
 aa=move(a,3);print('moved',a,aa,flush=True)
 T.append(sub(wpoint(aa),wpoint(a)))
H=[times(G1,30),add(times(G1,-14),G2)]
# tangent basis coordinate by class comparisons via 27 linear combinations
mulT=[[W0,t,add(t,t)] for t in T]
def direction(h):
 for i in range(3):
  for j in range(3):
   for k in range(3):
    v=add(add(mulT[0][i],mulT[1][j]),mulT[2][k])
    if zero(sub(h,v)):return (i,j,k)
 raise ValueError('not in first kernel')
print("direction 1",direction(H[0]),flush=True)
print("direction 2",direction(H[1]),flush=True)
print("Q-P",direction(sub(wpoint(QQ),WP)),flush=True)
# tangent at remaining disks by local move relative to a lifted point (any first lift)
