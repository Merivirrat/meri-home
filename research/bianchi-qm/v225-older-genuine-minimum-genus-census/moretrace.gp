default(parisizemax,2000000000);
read("reps.gp");
primelist(K)={my(A=List(),P,H);forprime(p=2,1000,P=idealprimedec(K,p);for(i=1,#P,H=idealhnf(K,P[i]);listput(A,[p^P[i].f,H[1,2],p,P[i].f,P[i]])));vecsort(Vec(A),[1,2])[1..100]};
for(i=1,#REPS,D=REPS[i][1];K=bnfinit(y^2-y+(D+1)/4);E=ellinit(REPS[i][3],K);J=ellglobalred(E)[1];P=primelist(K);ds=List();w=0;for(j=1,99,p=P[j][3];if(P[j][4]!=1||p!=P[j+1][3]||p==D||matdet(J)%p==0,next);t=ellap(E,P[j][5]);u=ellap(E,P[j+1][5]);if(t!=u,listput(ds,[p,t,u]));if(!w&&((t%p!=0)!=(u%p!=0)||((t%p!=0)&&(u%p!=0)&&core(t^2-4*p)!=core(u^2-4*p))),w=[p,t,u]));if(w==0,error("no nonQcurve witness"));print([D,REPS[i][2],w,Vec(ds)]));
print("PASS");
