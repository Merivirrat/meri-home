x;y;a;
read("bianchi-dyadic-A4-screen/scope-models.gp");read("bianchi-local-orientation-deep/scan-data.gp");
{
for(kk=1,2,DD=[31,59][kk];K=nfinit(y^2-y+(DD+1)/4);b=Mod(y,K.pol);S=if(DD==31,S31,S59);H=if(DD==31,DEEP31,DEEP59);if(#H!=#S,error("scope"));checks=0;maxq=0;
for(j=1,#H,if(H[j][1]!=S[j][1],error("source row"));n=H[j][2];if(n==1||n==99,next);W=H[j][3];if(W[1]!=n,error("depth tuple"));l=W[2];f=W[3];tag=W[4];t=W[5];u=W[6];q=l^f;
 E=ellintegralmodel(ellinit(subst(S[j][2],a,b),K));P=idealprimedec(K,l);P=select(p->p.f==f&&(if(#P==1,tag==0,nfmodpr(K,b,nfmodprinit(K,p))==tag)),P);if(#P!=1,error("prime identity"));p=P[1];L=elllocalred(E,p);if(L[1]!=0,error("not good"));Em=ellchangecurve(E,L[3]);if(idealval(K,Em.disc,p)!=0||sum(i=1,5,idealval(K,Em[i],p)<0)>0,error("bad local model"));
 M=nfmodprinit(K,p);v=vector(5,i,nfmodpr(K,Em[i],M));bb=nfmodpr(K,b,M);if(l==2,error("unexpected dyadic deep witness"));
 T=if(f==1,vector(l,k,bb-bb+(k-1)),vector(q,k,(k-1)%l+((k-1)\l)*bb));if(#Set(T)!=q,error("finite field enumeration"));
 tr=-sum(k=1,#T,my(X=T[k],h=(v[1]*X+v[3])^2+4*(X^3+v[2]*X^2+v[4]*X+v[5]));if(!h,0,if(h^((q-1)/2)==1,1,-1)));
 if(tr!=t,error("trace mismatch"));if(t%l==0||t^2-4*q!=-7*u^2||7^(2*n)<=16*q||n<=valuation(t^2-4*q,7),error("depth condition"));
 ff=factor(u);if(sum(i=1,matsize(ff)[1],ff[i,1]!=7&&kronecker(ff[i,1],7)!=1),error("Frobenius order conductor"));checks++;maxq=max(maxq,q);
);
print("D",DD," independently counted selected ",checks," local witnesses, max q ",maxq," PASS");
);
}
