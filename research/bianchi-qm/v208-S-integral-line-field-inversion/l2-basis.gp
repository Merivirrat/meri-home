default(realprecision,80);
P=x^6-2*x^5-166*x^4+628*x^3+10845*x^2-88538*x+190306;
B=bnfinit(P,1);Ksub=nfsubfields(B,2)[1];ii=Mod((2*Ksub[2]+polcoef(Ksub[1],1))/sqrtint(-poldisc(Ksub[1])),P);if(ii^2!=-1,error("K field"));S=concat(idealprimedec(B,2),idealprimedec(B,11));U=bnfsunit(B,S);G=concat(U[1],concat(B.fu,[B.tu[2]]));if(matrix(4,#G,i,j,idealval(B,G[j],S[i]))!=matrix(4,7,i,j,i==j),error("S valuation"));
print(G);
