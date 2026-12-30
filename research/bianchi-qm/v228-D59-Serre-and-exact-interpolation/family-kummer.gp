default(parisizemax,1000000000);
one(D,A,B,r,d0,delta,K)={my(d=r^3+A*r+B,rs,a1,a3,z,v);if(3*r^4+6*A*r^2+12*B*r-A^2!=0,error("not 3-line"));rs=nfroots(K,x^2-d/d0);if(#rs!=2,error("quadratic line char mismatch"));a1=3*r^2+A;a3=2*d^2;z=a1^3-27*a3;if(!ispower(norm(z)*delta,3,&v),error("norm cancellation"));print([D,r,d,d0,rs[1],a1,a3,z,factor(norm(z)),delta,v]);};
K=bnfinit(y^2-y+8);a=Mod(y,K.pol);one(31,81648*a-2083104,-70462224*a+1134930960,1116,93,1/10,K);
K=bnfinit(y^2-y+15);a=Mod(y,K.pol);one(59,-825*a+4650,10160*a+119686,-5*a+11,177,2,K);
print("PASS");
