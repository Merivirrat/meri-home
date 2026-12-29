from local5 import *
def total(xs):
 r=0
 for x in xs:r=a(r,x)
 return r
def prod(xs):
 r=1
 for x in xs:r=m(r,x)
 return r
def seed(q):
 v=[N[t] for t in v0] if q==Q else [d(a(m(s(1,m(3,sq(q))),v0[i]),m(m(2,q),s(v0[(i+1)%3],v0[(i+2)%3]))),a(1,m(3,sq(q)))) for i in range(3)]
 n=prod(v);t=d(n,3);z=d(18%5,n);l=d(s(12%5,m(3,sq(t))),cube(t))
 x=[a(4,m(l,a(t,u))) for u in v];B=[d(s(3,u),u) for u in v]
 assert prod(B)==s(z,1)
 return z,x,B
def neg2(z,x,B=None,debug=False):
 ss=a(sq(z),3);v=[s(u,d(ss,3)) for u in x];assert total(v)==0
 c=total([m(v[i],v[(i+1)%3]) for i in range(3)]);n=prod(v);t=d(s(9%5,sq(z)),6%5)
 def D(t):return s(s(n,m(2,m(c,t))),m(8%5,cube(t)))
 t0=d(N[m(3,n)],m(2,c));G=m(m(6%5,c),D(t0));X=d(G,s(t,t0));Y=m(z,D(t));Z=d(m(G,Y),sq(s(t,t0)))
 gA=m(m(6%5,c),s(N[m(2,c)],m(24%5,sq(t0))));gB=m(m(G,m(6%5,c)),N[m(24%5,t0)]);gC=N[m(m(48%5,c),sq(G))]
 assert sq(Z)==a(a(a(cube(X),m(gA,sq(X))),m(gB,X)),gC)
 lam=d(a(a(m(3,sq(X)),m(m(2,gA),X)),gB),m(2,Z))
 Xn=s(s(sq(lam),gA),m(2,X));Zn=s(Z,m(lam,s(X,Xn))) # -2P
 tn=a(t0,d(G,Xn));Yn=d(m(G,Zn),sq(Xn));zn=d(Yn,D(tn))
 xn=[d(s(s(m(4,n),m(8%5,cube(tn))),m(m(4,a(m(3,sq(tn)),c)),u)),D(tn)) for u in v]
 assert total(xn)==a(sq(zn),3) and prod(xn)==sq(s(sq(zn),1))
 if B is None:return zn,xn
 def line(tt,yy):
  xx=d(G,s(tt,t0));zz=d(m(G,yy),sq(s(tt,t0)))
  return s(s(zz,Z),m(lam,s(xx,X)))
 Bn=[N[d(line(N[u],D(N[u])),m(line(d(u,2),0),sq(B[i])))] for i,u in enumerate(v)]
 assert prod(Bn)==s(zn,1)
 if debug:print('v',v,'quartic',c,n,t,t0,'cubic',gA,gB,gC,'P',X,Z,'neg2',Xn,Zn,'output',zn,xn,Bn)
 return zn,xn,Bn
def first(z,x,sh,mult):
 ss=a(sq(z),3);n=sq(s(sq(z),1));gA=d(sq(ss),4);gB=d(m(ss,n),2)
 es=[N[sq(s(z,1))],N[sq(a(z,1))],N[d(n,4)]]
 P=(d(N[n],x[1]),0);P=(P[0],a(d(m(n,x[0]),x[1]),d(a(m(ss,P[0]),n),2)))
 R=None;P0=P
 if mult<0:P0=(P[0],N[P[1]]);mult=-mult
 while mult:
  if mult&1:R=plus(R,P0,gA,gB)
  P0=plus(P0,P0,gA,gB);mult//=2
 if sh>=0:R=plus(R,(es[sh],0),gA,gB)
 if R is None:raise ZeroDivisionError()
 X,Y=R;YY=s(Y,d(a(m(ss,X),n),2));x0=N[d(YY,X)];x1=N[d(n,X)];x2=s(s(ss,x0),x1)
 return z,[x0,x1,x2]
if __name__=='__main__':
 z,x,B=seed(5);print('seed',z,x,B)
 zn,xn,Bn=neg2(z,x,B,True)
 print('actual',exact_x(zn,xn,[sq(u) for u in Bn]))
 print('canonical',exact_x(zn,xn,[sq(s(zn,1)),1,1]))
