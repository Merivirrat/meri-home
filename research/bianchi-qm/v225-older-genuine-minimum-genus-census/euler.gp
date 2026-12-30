default(parisizemax,2000000000);
read("reps.gp");
for(i=1,#REPS,D=REPS[i][1];lab=REPS[i][2];K=bnfinit(y^2-y+(D+1)/4);E=ellinit(REPS[i][3],K);J=ellglobalred(E)[1];forprime(p=3,199,if(D%p==0||matdet(J)%p==0,next);V=idealprimedec(K,p);ap=vector(#V,j,ellap(E,V[j]));if(#ap==2,c=[1,-ap[1]-ap[2],ap[1]*ap[2]+2*p,-p*(ap[1]+ap[2]),p^2];print([D,lab,p,"split",c]),c=[1,0,-ap[1],0,p^2];print([D,lab,p,"inert",c]))));
print("PASS");
