default(parisizemax,1000000000);
K=bnfinit(y^2-y+8,1);a=Mod(y,K.pol);E=ellinit([81648*a-2083104,-70462224*a+1134930960],K);
J=ellglobalred(E)[1];print("conductor ",J," norm ",matdet(J)," norm factors ",factor(matdet(J)));
U(a,q)={my(A=2,B=a,C);for(i=2,12,C=a*B-q*A;A=B;B=C);B};
GG=0;for(i=1,2,p=[11,13][i];Q=idealprimedec(K,p);if(#Q!=1||Q[1].f!=2||idealval(K,J,Q[1]),error("not inert good"));t=ellap(E,Q[1]);U12=U(t,p^2);BB=(U12-1-p^24)*(U12-2*p^12);GG=gcd(GG,BB);print([p,t,U12,BB]));
print("gcd ",GG," factors ",factor(GG));
for(i=1,6,ell=[5,7,11,13,31,101][i];ok=0;forprime(p=2,1000,if(p==ell,next);Q=idealprimedec(K,p);for(j=1,#Q,pr=Q[j];if(idealval(K,J,pr),next);t=ellap(E,pr);q=idealnorm(K,pr);disc=(t*t-4*q)%ell;if(kronecker(disc,ell)==-1,print([ell,p,idealhnf(K,pr),t,q,disc]);ok=1;break));if(ok,break));if(!ok,error("no nonsquare witness",ell)));
print("PASS");
