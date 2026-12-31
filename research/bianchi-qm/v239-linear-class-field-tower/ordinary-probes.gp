default(parisizemax,1000000000);
K=bnfinit(y^2-y+8,1);a=Mod(y,K.pol);E=ellinit([81648*a-2083104,-70462224*a+1134930960],K);J=ellglobalred(E)[1];
for(i=1,2,C=[12,26][i];best=100;bestp=0;forprime(p=3,10000,if(p==31||matdet(J)%p==0,next);Q=idealprimedec(K,p);if(#Q!=2,next);t=vector(2,j,ellap(E,Q[j]));if(t[1]%p==0||t[2]%p==0,next);u=t[1]*t[2];n=1+max(logint(2*C,2),vecmax(vector(4*C+1,j,valuation(2*u/p-(j-2*C-1),2))));if(n<best,best=n;bestp=p;print([C,p,t,u,n,lift(Mod(2*u/p,2^n))]));if(best==logint(4*C,2)+1,break));print("best ",[C,bestp,best]));
