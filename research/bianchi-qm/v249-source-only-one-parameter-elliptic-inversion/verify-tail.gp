read("source-all.gp");
{for(i=1,#PALL,my(r=PALL[i],p=r[3],f=r[4],L=idealprimedec(K,p),V=if(f==2,L[1],select(PP->nfmodpr(K,a,PP)==(-r[2])%p,Vec(L))[1]),got=ellap(GT,V));if(got!=TRALL[i],error("Hecke mismatch",i,r,got,TRALL[i])););}
print("ALL 100 source local traces agree exactly");
KnownA=81648*a-2083104;KnownB=-70462224*a+1134930960;
IA=ellisomat(GT,0,1);k=0;
{for(i=1,#IA[1],my(m=IA[1][i],u2=(KnownB/m[2])/(KnownA/m[1]),u);if(nfeltispower(K,u2,2,&u),u=nfbasistoalg(K,u);if(m[1]*u^4==KnownA&&m[2]*u^6==KnownB,k=i;Uscale=u;print(["K-isomorphism from isogeny vertex",i,IA[2][1,i],u]);break)));}
if(!k,error("No isogenous known model"));
print("GLOBAL certificate: isogenous over K to previously independently certified v219 model");

AA=GT.a4;BB=GT.a6;PSI=3*x^4+6*AA*x^2+12*BB*x-AA^2;
fac=Vec(nffactor(K,PSI)[,1]);RR=select(h->poldegree(h)==1,fac);if(#RR!=1,error("degree3 subgroup not unique",RR));r=-polcoef(RR[1],0)/pollead(RR[1]);ff=x^3+AA*x+BB;if(subst(PSI,x,r)!=0||subst(ff,x,r)==0,error("invalid rational 3-subgroup"));
Anew=AA-10*(3*r^2+AA); Bnew=BB-14*(5*r^3+3*AA*r+2*BB);
xx=-x-4*r+2*(ff+subst(ff,x,r))/(x-r)^2;
if(ff*deriv(xx)^2!=xx^3+Anew*xx+Bnew,error("Vélu map identity"));
if(Anew*Uscale^4!=KnownA||Bnew*Uscale^6!=KnownB,error("Vélu map target mismatch"));
print(["EXPLICIT VELU 3-ISOGENY PASS, kernel x and coefficients",r,Anew,Bnew]);
