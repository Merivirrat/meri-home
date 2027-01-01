x;y;a;
read("bianchi-dyadic-A4-screen/scope-models.gp");read("bianchi-local-orientation-twistgood/data.gp");
\\ Given repeated mod7 Frobenius and v_7(D)>=3, prove scalar depth>=1 by x-division orbits.
scalar7(K,E,p)={my(L=elllocalred(E,p),Em=ellchangecurve(E,L[3]),M,b,R,F,n);if(L[1]!=0||idealval(K,Em.disc,p)!=0||sum(i=1,5,idealval(K,Em[i],p)<0)>0,error("not good model"));M=nfmodprinit(K,p);b=nfmodpr(K,Mod(y,K.pol),M);R=ellinit(vector(5,i,nfmodpr(K,Em[i],M)),b);F=factormod(elldivpol(R,7),b);if(sum(i=1,matsize(F)[1],poldegree(F[i,1],x)%7==0)>0,0,1)};
{
B=50000;
for(kk=1,2,DD=[31,59][kk];K=nfinit(y^2-y+(DD+1)/4);b=Mod(y,K.pol);S=if(DD==31,S31,S59);TW=if(DD==31,TW31,TW59);E=vector(#S,j,ellintegralmodel(ellinit(subst(S[j][2],a,b),K)));BEST=vector(#S,j,TW[j][2]);H=vector(#S,j,TW[j][3]);tests=0;pos=0;sc=0;
forprime(l=2,B,
 if(l==7,next);P=idealprimedec(K,l);if(l>1500&&#P!=2,next);
 for(k=1,#P,p=P[k];q=l^p.f;tag=if(#P==1,0,lift(nfmodpr(K,b,nfmodprinit(K,p))));
  for(j=1,#E,if(BEST[j]<=2||(BEST[j]==3&&q>600),next);EE=E[j];if(idealval(K,EE.disc,p)!=0&&elllocalred(EE,p)[1]!=0,next);
   t=ellap(EE,p);tests++;if(t%l==0,next);D=t^2-4*q;if(D>=0||D%7||!issquare(-D/7,&u),next);fac=factor(u);if(sum(i=1,matsize(fac)[1],fac[i,1]!=7&&kronecker(fac[i,1],7)!=1),next);
   vd=valuation(D,7);k0=0;if(vd>=3,k0=scalar7(K,EE,p);if(k0,sc++));n=max(2,vd+1-k0);while(7^(n+k0)<=abs(t)||(7^(n+k0)-abs(t))^2<=4*q,n++);pos++;
   if(n<BEST[j],BEST[j]=n;H[j]=[n,l,p.f,tag,t,u,k0];print("improved ",DD," ",S[j][1]," -> ",H[j]));
  );
 );
 if(l>1500&&vecmax(BEST)<=3,break);
);
print("D",DD," rational split-prime bound ",B," exact trace tests ",tests," positive observations ",pos," scalar7 positive ",sc," union depths ",vector(6,n,sum(j=1,#BEST,BEST[j]<=n)));print("remaining >4 ",vector(sum(j=1,#BEST,BEST[j]>4),k,select(j->BEST[j]>4,vector(#BEST,j,j))[k]));
write("bianchi-local-orientation-expanded/data.gp","EX",DD,"=",vector(#S,j,[S[j][1],BEST[j],H[j]]),";\n");
);
}
