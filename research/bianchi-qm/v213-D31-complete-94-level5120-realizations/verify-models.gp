read("data.gp");read("models.gp");
K=bnfinit(y^2-y+8,1);P=List();forprime(p=2,1000,Q=idealprimedec(K,p);for(i=1,#Q,pr=Q[i];H=idealhnf(K,pr);listput(P,[idealnorm(K,pr),H[1,2],pr])));P=vecsort(Vec(P),[1,2]);P=P[1..100];Q5=idealprimedec(K,5);
for(i=1,#M,lab=M[i][1];A=Mod(M[i][2],K.pol);B=Mod(M[i][3],K.pol);E=ellinit([0,A,0,B,0],K);N=ellglobalred(E)[1];if(N!=M[i][4],error("conductor mismatch"));l=0;for(j=1,#Labs,if(Labs[j]==lab,l=j;break));if(!l,error("label"));T=vector(100,k,ellap(E,P[k][3]));if(T!=Traces[l],error("trace mismatch"));ok=0;for(k=1,2,if(idealval(K,N,Q5[k])==1&&idealval(K,N,Q5[3-k])==0&&idealval(K,E.j,Q5[k])<0,ok=1;print(lab," cond ",N," 100/100 exact; asymmetric j valuation at5 ",idealval(K,E.j,Q5[k]))));if(!ok,error("genuine witness")));
print("PASS ",#M);
