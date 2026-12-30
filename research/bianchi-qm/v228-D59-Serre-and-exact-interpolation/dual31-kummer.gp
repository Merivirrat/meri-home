K=bnfinit(y^2-y+8);a=Mod(y,K.pol);A=81648*a-2083104;B=-70462224*a+1134930960;
R=nfroots(K,x^4+2*A*x^2+4*B*x-A^2/3);if(#R!=1,error("wrong rational line"));r=R[1];AA=-9*A-30*r^2;BB=-27*B-42*A*r-70*r^3;if([AA,BB]!=[-734832*a-18615744,-1924525008*a-30298907952],error("bad dual"));
A=AA;B=BB;r=-3348;d=r^3+A*r+B;S=nfroots(K,x^2-d);if(#S!=2,error("not square"));if(3*r^4+6*A*r^2+12*B*r-A^2!=0,error("3 line"));a1=3*r^2+A;a3=2*d^2;z=a1^3-27*a3;delta=1/505;if(!ispower(norm(z)*delta,3,&v),error("norm"));
print([r,S[1],d,a1,a3,z,factor(norm(z)),delta,v]);print("PASS");
