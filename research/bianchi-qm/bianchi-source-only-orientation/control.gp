x;y;t;
{
p=7;n=3;k=1;q=128;tr=13;D=tr^2-4*q;if(D!=-343,error("control discr"));
 A=[0,D/p^(2*k);1,0];M=Mod(1,p^n)*(tr*matid(2)+p^k*A)/2;Abad=[0,0;1,0];Mbad=Mod(1,p^n)*(tr*matid(2)+p^k*Abad)/2;
 if(trace(M)!=Mod(tr,p^n)||matdet(M)!=Mod(q,p^n)||trace(Mbad)!=Mod(tr,p^n)||matdet(Mbad)!=Mod(q,p^n),error("trace/det"));
 X=Mod(1,p^(n-k))*A;Xbad=Mod(1,p^(n-k))*Abad;if(X^2!=Mod(D/p^(2*k),p^(n-k))*matid(2)||Xbad^2==Mod(D/p^(2*k),p^(n-k))*matid(2),error("normalized compatibility"));
 print("trace/det coincide for M and Mbad mod343; good normalized square ",X^2," bad ",Xbad^2," expected ",Mod(D/p^(2*k),p^(n-k)));
 \\ E0 is ordinary over F2, trace -1, its F128 Frobenius equals π2^7=10+7π2.
 F=ffgen([2,1],t);E0=ellinit([1,0,0,0,1],F);if(2+1-ellcard(E0)!=-1,error("F2 trace"));
 z=Mod(x,x^2+x+2);if(z^7!=10+7*z||2*z^7-tr!=7*(2*z+1),error("exact Frobenius relation"));
 L=ffgen([2,42],y);EE=ellinit([1,0,0,0,1],L);Z7=0;for(j=1,30,w=(L+L^j+1)^((2^42-1)/7);if(w!=0&&w!=1,Z7=w;break));if(!Z7||Z7^7!=1,error("root of unity"));
 R=polrootsmod(elldivpol(EE,7),L);if(#R!=24,error("torsion roots"));P=0;NP=0;
 for(j=1,#R,Y=ellordinate(EE,R[j]);if(#Y!=2,error("ordinates"));u=[R[j],Y[1]];v=elladd(EE,ellmul(EE,[u[1]^2,u[2]^2],2),u);if(v!=[0],P=u;NP=v;break));if(P==0||NP==0||ellmul(EE,P,7)!=[0]||ellmul(EE,NP,7)!=[0],error("torsion witness"));
 \\ normalized X/p = 2π2+1. Also verify squarezero on the selected point.
 if(elladd(EE,ellmul(EE,[NP[1]^2,NP[2]^2],2),NP)!=[0],error("not nilpotent"));z0=ellweilpairing(EE,P,NP,7);d=0;for(j=1,6,if(z0==Z7^j,d=j;break));if(!d,error("nonzero pairing exponent"));
 eSign=kronecker(d,7);N=Mod(1,7)*A;v=[Mod(1,7),Mod(0,7)]~;s=kronecker(lift(matdet(matconcat([v,N*v]))),7);C=Mod(1,7)*[1,0;0,3];NN=C*N*C^-1;vv=C*v;ss=kronecker(lift(matdet(matconcat([vv,NN*vv]))),7);if(s!=1||ss!=-1,error("orientation change"));
 print("E/F128 trace13, scalar depth exactly1, normalized Weil exponent ",d," sign ",eSign," source signs ",s," ",ss," allowed orientations ",eSign*s," ",eSign*ss);
 print("PASS exact finite lift test and local nilpotent sign readout in a scalar-mod-seven control");
}
