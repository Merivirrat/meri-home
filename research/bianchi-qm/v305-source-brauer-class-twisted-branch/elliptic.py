"""Direct count on y²=z(4x³−4x²−40x−79); K=Q[a]/(a²−a+1), z=2+a."""
def kr(x,p):return 0 if x%p==0 else 1 if pow(x%p,(p-1)//2,p)==1 else -1
for p in [5,17,23,29,41,47]:
 assert p%3==2
 def add(x,y):return((x[0]+y[0])%p,(x[1]+y[1])%p)
 def mul(x,y):
  u,v=x;w,z=y;return ((u*w-v*z)%p,(v*w+u*z+v*z)%p)
 def norm(x):
  u,v=x;return (u*u+u*v+v*v)%p
 def cub(x):return add(mul(add(mul(add(mul((4,0),x),(-4,0)),x),(-40,0)),x),(-79,0))
 orig=-sum(kr(4*x**3-4*x*x-40*x-79,p) for x in range(p))
 tr=-sum(kr(norm(mul((2,1),cub((u,v)))),p) for u in range(p) for v in range(p))
 assert tr==kr(7,p)*(orig*orig-2*p)
 assert 2*p+kr(7,p)*tr==orig**2
 print(p,orig,tr,2*p+kr(7,p)*tr)
print('PASS: all six original-good odd inert traces of the explicit sample tested.')
