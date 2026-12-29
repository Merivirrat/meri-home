import itertools
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def leg(x,p):return 0 if x%p==0 else 1 if pow(x%p,(p-1)//2,p)==1 else -1
def constants(a,b,k1,k2,k3):
 ds=[(1,1),(8,2*a),mul((2,2),(2,b))]
 return [mul(c,(1,0) if k==0 else (0,1)) for c,k in zip(ds,[k1,k2,k3])]
roots=[(0,1),(1,2),(-1,2)]
def ok(p,r,asgn):
 ds=constants(*asgn)
 out=[]
 for u in [*range(p),None]:
  a,b=(u,1) if u is not None else (1,0)
  if any(leg(d*((a+sh*b)**2+(y*b)**2),p)==-1 for d,(sh,y) in zip([2,17,10],roots)):continue
  if any(all(leg(a+root[0]*b+root[1]*b*rr,p) in [0,sg*leg(d[0]+d[1]*rr,p)] for root,d in zip(roots,ds) for rr in [r,-r]) for sg in [-1,1]):out.append(u)
 return out
assign=list(itertools.product([-1,1],[-1,1],[1],[0],[0]))
for p,r in [(13,5),(29,12)]:
 assert (r*r+1)%p==0
 d={a:ok(p,r,a) for a in assign}
 print(p,r,[(a,ok(p,r,a)) for a in itertools.product([-1,1],[-1,1],[1],[0],[0])])
 assign=[a for a in assign if d[a]]
 print("surviving assignments",assign)
assert assign==[(1,-1,1,0,0)]
print("Unique Gaussian classes, no rank-zero cover calculations required.")
