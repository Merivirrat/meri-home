x;y;K=nfinit(y^2-y+226);a=Mod(y,K.pol);
{
for(i=1,2,jj=[110592,27][i];k=jj/(1728-jj);P=x^3+3*k*x+2*k;Q=if(i==1,x^3-6*x-2,x^3-6*x-12);sg=if(i==1,-43,43);DD=poldisc(Q);
 if(!polisirreducible(Q)||#nffactor(K,Q)[,1]!=1,error("irreducibility"));if(#nfroots(K,x^2-DD)>0||#nfroots(K,x^2-DD/sg)!=2,error("sign equality"));
 EM=nfisincl(P,Q);if(#EM==0||subst(P,x,Mod(EM[1],Q))!=0,error("cubic identification"));
 print(jj," actual cubic ",Q," root embedding ",EM[1]," discr ",DD," sign ",sg);
);
}
