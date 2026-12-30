default(parisizemax,2000000000);
read("reps.gp");
cc(z,K)=Mod(subst(lift(z),y,1-y),K.pol);
witness(E,F,K)={my(NE=ellglobalred(E)[1],NF=ellglobalred(F)[1],P,Q,t,u);if(NE!=NF,return(["different conductors",NE,NF]));forprime(p=2,1000,P=idealprimedec(K,p);for(i=1,#P,Q=P[i];if(idealval(K,NE,Q)||idealval(K,NF,Q),next);t=ellap(E,Q);u=ellap(F,Q);if(t!=u,return([idealnorm(K,Q),idealhnf(K,Q)[1,2],t,u]))));0};
n=0;
for(i=1,#REPS,D=REPS[i][1];K=bnfinit(y^2-y+(D+1)/4);E=ellinit(REPS[i][3],K);for(j=i+1,#REPS,if(REPS[j][1]!=D,next);F=ellinit(REPS[j][3],K);Fc=ellinit(apply(z->cc(z,K),REPS[j][3]),K);A=witness(E,F,K);B=witness(E,Fc,K);if(A==0||B==0,error("no separation",D,REPS[i][2],REPS[j][2]));print([D,REPS[i][2],REPS[j][2],A,B]);n++));
print("PASS ",n);
