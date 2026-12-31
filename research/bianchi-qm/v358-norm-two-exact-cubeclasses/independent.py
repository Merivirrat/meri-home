from common import Split,evalvars,gen,product,v,evaluate
def upper(G):
 p,s=G.p,G.s;im=set()
 def disc(t,n,inv):
  b,d=(1,t) if inv else(t,1)
  P,Q,r=evaluate(b,d);l=[b+d+3*s*d,b+d-3*s*d,3*b-d+3*s*d,3*b-d-3*s*d]
  vp,vq=v(P,p),v(Q,p)
  if n>vp and n>vq and G.cl(P,Q):return
  if n>vp or n>vq:
   same=G.cl(P) if n>vp else G.cl(Q)
   e=[]
   for a,b in [(l[0],l[1]),(l[2],l[3])]:
    if n>v(a,p):e.append(G.sub(G.times(G.cl(a),2),same))
    elif n>v(b,p):e.append(G.sub(same,G.times(G.cl(b),2)))
    else:break
   if len(e)==2:im.add(tuple(e));return
  assert n<12
  for a in range(p):disc(t+a*p**n,n+1,inv)
 for a in range(p):disc(a,1,False)
 disc(0,1,True);return im
S=(7,31);cond=[];opts=[]
for p in (*S,13,19,37,43,61,67,73,79,97,103,109,127,139,151,157,163,181,193,199,211):
 G=Split(p);im=upper(G);cond.append((G,im))
 if p in S:
  os=sorted({tuple(x//3 for x in z) for z in im})
  opts.append(os);print(p,'vals',os)
V=[(A,B,*v7,*v31) for v7,v31,A,B in product(*opts,range(3),range(3))]
for G,im in cond:
 cc=[G.cl(G.w),evalvars(7,G),evalvars(31,G)]
 def val(a,b,c):return G.add(G.times(cc[0],a),G.add(G.times(cc[1],b),G.times(cc[2],c)))
 V=[z for z in V if (val(z[0],z[2],z[4]),val(z[1],z[3],z[5])) in im]
 print(G.p,len(im),len(V))
print('global labels',V)
