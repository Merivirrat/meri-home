from second5 import *
z,x,B=seed(119)
for op in map(int,'4887838'):
 if op==8:z,x,B=neg2(z,x,B)
 else:z,x=first(z,x,(op%4)-1,-2 if op<4 else 4)
 print(op,z,x,B)
print('exact',exact_x(z,x,[sq(u) for u in B]))
ss=a(sq(z),3);n=sq(s(sq(z),1));gA=d(sq(ss),4);gB=d(m(ss,n),2)
X=d(N[n],x[1]);Y=a(d(m(n,x[0]),x[1]),d(a(m(ss,X),n),2));P=(X,Y);R=P;o=1
while R is not None:R=plus(R,P,gA,gB);o+=1
print('first component order',o)
