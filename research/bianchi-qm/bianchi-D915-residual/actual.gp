x;a;K=nfinit(a^2-a+229);P=x^3-375*x/61-250/61;Q=x^3-15*x-16;
if(poldisc(Q)!=6588||poldisc(Q)!=36*183,error("cubic discriminant"));
if(!polisirreducible(Q)||#nffactor(K,Q)[,1]!=1,error("irreducibility"));
if(#nfroots(K,x^2-183)!=0,error("sign nontrivial"));
if(#nfroots(K,x^2+915)!=2,error("K"));
if(-915/183!=-5,error("sign equivalence"));
EM=nfisincl(P,Q);if(#EM==0||subst(P,x,Mod(EM[1],Q))!=0,error("division field"));
print("actual 2-division root in cubic ",EM[1]," exact S3 sign quadratic K(sqrt(-5))");
