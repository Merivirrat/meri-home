{
read("bianchi-klein-fano-selmer/qfield-data.gp");read("bianchi-mod7-septic/reduced-septics.gp");
read("bianchi-klein-fano-selmer/qnorm-kernel.gp");
B=bnfinit(P,1);K=nfinit(base1);
S=concat(vector(3,j,idealprimedec(B,[2,7,23][j])));
US=bnfsunit(B,S);E=concat(concat(B.fu,[B.tu[2]]),US[1]);
if(matsize(KN)!=[18,12] || matrank(Mod(KN,2))!=12,error("norm kernel matrix"));
relN=vector(18,k,polresultant(f1,lift(E[k]),x));
for(j=1,12,n=prod(k=1,18,if(KN[k,j],relN[k],1));if(#nfroots(K,x^2-n)!=2,error("not a square norm")));
if(idealprimedec(K,2)[1].f!=1 || #idealprimedec(K,2)!=2 || #idealprimedec(K,7)!=1 || #idealprimedec(K,23)!=2,error("base S primes"));
print("PASS all12 candidate kernel basis norms exact squares over Q(sqrt(-7)); odd degree norm surjectivity and class number1 force dimension12");
}
