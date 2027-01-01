x;y;a;
read("bianchi-dyadic-A4-screen/scope-models.gp");read("bianchi-local-orientation-twistgood/data.gp");read("bianchi-local-orientation-expanded/data.gp");read("bianchi-local-orientation-isogeny/data.gp");
{
for(kk=1,2,DD=[31,59][kk];K=nfinit(y^2-y+(DD+1)/4);b=Mod(y,K.pol);S=if(DD==31,S31,S59);TW=if(DD==31,TW31,TW59);H=if(DD==31,EX31,EX59);ISO=if(DD==31,ISO31,ISO59);ISOL=Set(vector(#ISO,j,ISO[j][1]));if(#H!=#S,error("scope"));checks=0;maxq=0;scalar=0;
for(j=1,#H,if(H[j][1]!=S[j][1]||TW[j][1]!=S[j][1],error("source row"));n=H[j][2];if(n<=4&&setsearch(ISOL,H[j][1])||n>4&&!setsearch(ISOL,H[j][1]),error("partition"));if(n==TW[j][2],next);W=H[j][3];if(W[1]!=n||#W!=7,error("depth tuple"));l=W[2];f=W[3];tag=W[4];t=W[5];u=W[6];k0=W[7];q=l^f;
 E=ellintegralmodel(ellinit(subst(S[j][2],a,b),K));P=idealprimedec(K,l);P=select(p->p.f==f&&(if(#P==1,tag==0,nfmodpr(K,b,nfmodprinit(K,p))==tag)),P);if(#P!=1,error("prime identity"));p=P[1];L=elllocalred(E,p);if(L[1]!=0,error("not good"));Em=ellchangecurve(E,L[3]);if(idealval(K,Em.disc,p)!=0||sum(i=1,5,idealval(K,Em[i],p)<0)>0,error("bad local model"));
 M=nfmodprinit(K,p);v=vector(5,i,nfmodpr(K,Em[i],M));bb=nfmodpr(K,b,M);if(l==2,error("unexpected dyadic deep witness"));
 T=if(f==1,vector(l,k,bb-bb+(k-1)),vector(q,k,(k-1)%l+((k-1)\l)*bb));if(#Set(T)!=q,error("finite field enumeration"));
 tr=-sum(k=1,#T,my(X=T[k],h=(v[1]*X+v[3])^2+4*(X^3+v[2]*X^2+v[4]*X+v[5]));if(!h,0,if(h^((q-1)/2)==1,1,-1)));
 if(tr!=t,error("trace mismatch"));if(t%l==0||t^2-4*q!=-7*u^2||n+k0<=valuation(t^2-4*q,7)||7^(n+k0)<=abs(t)||(7^(n+k0)-abs(t))^2<=4*q,error("depth condition"));
 ff=factor(u);if(sum(i=1,matsize(ff)[1],ff[i,1]!=7&&kronecker(ff[i,1],7)!=1),error("Frobenius order conductor"));
 if(k0,if(k0!=1,error("only scalar depth one checked"));R=ellinit(v,bb);ps7=elldivpol(R,7);if(poldegree(ps7,x)!=24||poldisc(ps7)==0,error("division polynomial"));U=Mod(x,ps7);if(U^(q^3)!=U,error("Frob mod7 not scalar"));scalar++);
 checks++;maxq=max(maxq,q);print("PASS ",DD," ",H[j][1]," level exponent ",n," q=",q," t=",t," k>=",k0);
);
print("D",DD," independently counted improved ",checks," local witnesses, max q ",maxq," scalar-certified ",scalar," exact partition local exclusion ",#S-#ISO," global anti isogeny ",#ISO);
);
}
