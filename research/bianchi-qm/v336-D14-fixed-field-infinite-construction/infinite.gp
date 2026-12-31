D=-29;E=ellinit([0,-26,0,-343,0]);Et=ellinit([0,754,0,-288463,0]);P=[-841,13456];
if(!ellisoncurve(Et,P),error("base P"));
N11=ellcard(ellinit(Et,Mod(1,11)));N13=ellcard(ellinit(Et,Mod(1,13)));if(N11!=12||N13!=18||ellmul(Et,P,gcd(N11,N13))==[0],error("torsion certificate"));print("P non-torsion via #E(F11)=12 #E(F13)=18");
N3=ellcard(ellinit(Et,Mod(1,3)));if(N3!=6||valuation(Et.disc,3)!=0,error("good reduction at3"));T=ellmul(Et,P,N3);
z0=Mod(z,z^4+60*z^2+784);s=(z0-28/z0)/2;i0=(z0+28/z0)/2;if(s^2!=-29||i0^2!=-1,error("biquadratic"));U=4*i0*s+11;V=2*i0*U;if(!ellisoncurve(E,[U,V]),error("initial"));
for(n=1,2,Tn=ellmul(Et,T,n);R=[Tn[1]/D,Tn[2]/(D*s)];if(!ellisoncurve(E,R),error("twist map"));B=elladd(E,[U,V],R);xx=B[2]/(2*i0*B[1]);yy=(B[1]+2*xx^2-13)/(2*i0);xx=lift(xx);ww=lift(yy/s);if(poldegree(xx,z)>0||poldegree(ww,z)>0||29*ww^2!=xx^4-13*xx^2+128||valuation(xx,3)!=0,error("quartic sample"));print("n=",n," x height digits ",#Str(xx)," rational 3-unit PASS"));
