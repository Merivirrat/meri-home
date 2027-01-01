x;y;a;
read("bianchi-dyadic-A4-screen/scope-models.gp");read("bianchi-local-orientation-pruning/positive31full.gp");read("bianchi-local-orientation-pruning/positive-inert.gp");read("bianchi-local-orientation-good2/good2-data.gp");
{
B=1500;
for(kk=1,2,DD=[31,59][kk];K=nfinit(y^2-y+(DD+1)/4);b=Mod(y,K.pol);S=if(DD==31,S31,S59);E=vector(#S,j,ellintegralmodel(ellinit(subst(S[j][2],a,b),K)));W=if(DD==31,Set(concat(vector(#AA31,k,AA31[k][1]),vector(#VV31,k,VV31[k][1]))),setunion(Set(AA59),Set(VV59)));G=if(DD==31,GOOD31,GOOD59);W=setunion(W,Set(vector(#G,j,G[j][1])));BEST=vector(#S,j,if(setsearch(W,S[j][1]),1,99));H=vector(#S,j,if(BEST[j]==1,[1,0,0,0,0],[]));POS=List();tests=0;
forprime(l=2,B,
 if(l==7,next);P=idealprimedec(K,l);
 for(k=1,#P,p=P[k];q=l^p.f;tag=if(#P==1,0,lift(nfmodpr(K,b,nfmodprinit(K,p))));
  for(j=1,#E,if(BEST[j]==1,next);EE=E[j];if(idealval(K,EE.disc,p)!=0&&elllocalred(EE,p)[1]!=0,next);
   t=ellap(EE,p);tests++;if(t%l==0,next);D=t^2-4*q;if(D>=0||D%7||!issquare(-D/7,&u),next);fac=factor(u);if(sum(i=1,matsize(fac)[1],fac[i,1]!=7&&kronecker(fac[i,1],7)!=1),next);
   n=valuation(D,7)+1;while(7^(2*n)<=16*q,n++);listput(POS,[S[j][1],l,p.f,tag,t,u,n]);if(n<BEST[j],BEST[j]=n;H[j]=[n,l,p.f,tag,t,u]);
  );
 );
);
print("D",DD," rational-prime bound ",B," exact trace tests ",tests," positive observations ",#POS," union through levels ",vector(5,k,sum(j=1,#BEST,BEST[j]<=k)));print("remaining >4 ",vector(sum(j=1,#BEST,BEST[j]>4),k,select(j->BEST[j]>4,vector(#BEST,j,j))[k]));
write("bianchi-local-orientation-deep/scan-data.gp","DEEP",DD,"=",vector(#S,j,[S[j][1],BEST[j],H[j]]),";\n");
);
}
