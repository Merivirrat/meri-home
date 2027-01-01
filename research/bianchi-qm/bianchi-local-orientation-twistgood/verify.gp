x;y;a;
read("bianchi-dyadic-A4-screen/scope-models.gp");read("bianchi-local-orientation-deep/scan-data.gp");read("bianchi-local-orientation-twistgood/data.gp");
{
for(kk=1,2,DD=[31,59][kk];K=nfinit(y^2-y+(DD+1)/4);b=Mod(y,K.pol);S=if(DD==31,S31,S59);DEEP=if(DD==31,DEEP31,DEEP59);TW=if(DD==31,TW31,TW59);n0=0;
for(j=1,#TW,if(TW[j][1]!=S[j][1]||DEEP[j][1]!=S[j][1],error("scope"));if(TW[j][2]==DEEP[j][2],next);W=TW[j][3];if(W[1]!=1||W[2]!=2||W[3]!=1||W[6]!=1,error("unexpected twist witness"));
 l=W[2];tg=W[4];d=Mod(W[7],K.pol);P=idealprimedec(K,l);pp=select(p->nfmodpr(K,b,nfmodprinit(K,p))==tg,P);if(#pp!=1,error("base prime"));p=pp[1];E=ellinit(subst(S[j][2],a,b),K);Et=ellintegralmodel(ellinit([-d^2*E.c4/48,-d^3*E.c6/864],K));L=elllocalred(Et,p);if(L[1]!=0,error("twist not good"));Em=ellchangecurve(Et,L[3]);if(idealval(K,Em.disc,p)!=0||sum(i=1,5,idealval(K,Em[i],p)<0)>0,error("twist local model"));M=nfmodprinit(K,p);v=vector(5,i,nfmodpr(K,Em[i],M));cnt=1+sum(i=0,1,sum(jj=0,1,my(X=i,Y=jj);Y^2+v[1]*X*Y+v[3]*Y==X^3+v[2]*X^2+v[4]*X+v[5]));tr=3-cnt;if(tr!=W[5]||abs(tr)!=1,error("twist trace"));n0++;print("PASS ",DD," ",TW[j][1]," d=",lift(d)," trace ",tr);
);
print("D",DD," selected twist-good witness count ",n0);
);
}
