x;y;a;
read("bianchi-dyadic-A4-screen/scope-models.gp");read("bianchi-local-orientation-deep/scan-data.gp");
\\ Complete local squareclass reps at v; for odd residue use 1,u,pi,u pi.
localtwists(K,bb,p)={my(l=p.p,pi=nfbasistoalg(K,p[2]),M=nfmodprinit(K,p),q=l^p.f,R=if(p.f==1,vector(l,k,k-1),vector(q,k,(k-1)%l+((k-1)\l)*bb)),V,L,n);if(idealval(K,pi,p)!=1,error("uniformizer"));
 if(l!=2,u=select(u->my(z=nfmodpr(K,u,M));z!=0&&z^((q-1)/2)!=1,R)[1];return([pi,u*pi]));
 V=concat([pi],concat(vector(2*(p.e),j,vector(p.f,k,1+pi^j*bb^(k-1)))));n=#V;vector(2^n-1,j,prod(k=1,n,if(bittest(j,k-1),V[k],1)))
};
{
for(kk=1,2,DD=[31,59][kk];K=nfinit(y^2-y+(DD+1)/4);bb=Mod(y,K.pol);S=if(DD==31,S31,S59);HD=if(DD==31,DEEP31,DEEP59);BEST=vector(#S,j,HD[j][2]);H=vector(#S,j,HD[j][3]);checks=0;twtested=0;goodt=0;POSS=List();
for(j=1,#S,if(BEST[j]==1,next);E=ellintegralmodel(ellinit(subst(S[j][2],a,bb),K));L=ellglobalred(E);N=L[4];
 for(k=1,matsize(N)[1],p=N[k,1];l=p.p;if(l==7||idealval(K,E.j,p)<0,next);q=l^p.f;checks++;D=localtwists(K,bb,p);found=0;
  for(m=1,#D,d=D[m];if(!d,next);Et=ellintegralmodel(ellinit([-d^2*E.c4/48,-d^3*E.c6/864],K));twtested++;if(elllocalred(Et,p)[1]!=0,next);found=1;break);
  if(!found,next);goodt++;t=ellap(Et,p);if(t%l==0,next);disc=t^2-4*q;if(disc>=0||disc%7||!issquare(-disc/7,&u),next);ff=factor(u);if(sum(i=1,matsize(ff)[1],ff[i,1]!=7&&kronecker(ff[i,1],7)!=1),next);
  \\ First level good2 exception; otherwise deep theorem (k=0), sharp Hasse interval.
  if((q==2&&abs(t)==1)||(q==4&&abs(t)==3),n=1,n=valuation(disc,7)+1;while(7^n<=abs(t)||(7^n-abs(t))^2<=4*q,n++));tag=if(p.f==1,lift(nfmodpr(K,bb,nfmodprinit(K,p))),0);listput(POSS,[S[j][1],l,p.f,tag,t,u,n,lift(d)]);
  if(n<BEST[j],BEST[j]=n;H[j]=[n,l,p.f,tag,t,u,lift(d)]);
 );
);
print("D",DD," additive pot.good places tested ",checks," twists ",twtested," actual good twists ",goodt," criterion positives ",#POSS," union depths ",vector(5,n,sum(j=1,#BEST,BEST[j]<=n)));print("new selected ",select(z->#z[3]==7,vector(#S,j,[S[j][1],BEST[j],H[j]])));
write("bianchi-local-orientation-twistgood/data.gp","TW",DD,"=",vector(#S,j,[S[j][1],BEST[j],H[j]]),";\n");
);
}
