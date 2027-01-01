unc(pr,a)=nfislocalpower(B,pr,a,2)||nfislocalpower(B,pr,-3*a,2);
sq7(pr,a)={my(v=idealval(B,a,pr),pi=nfbasistoalg(B,pr[2]),R);if(v%2,return(0));if(idealval(B,pi,pr)!=1,error("uniformizer"));R=nfmodpr(B,a/pi^v,nfmodprinit(B,pr));if(R==0,error("valuation normalization"));R^((7^pr.f-1)/2)==1};
{
read("bianchi-klein-fano-selmer/qfield-data.gp");read("bianchi-klein-fano-selmer/qleft.gp");B=bnfinit(P,1);S=concat(vector(3,j,idealprimedec(B,[2,7,23][j])));E=concat(concat(B.fu,[B.tu[2]]),bnfsunit(B,S)[1]);
qq=Mod(q,P);D=idealprimedec(B,2);tau=(1+qq)/2;
loc=vector(2,j,select(pr->idealval(B,[tau,tau-1][j],pr)>0,D));
I7=idealprimedec(B,7);print("7 places ",vector(#I7,k,[I7[k].e,I7[k].f]));if(vecsort(vector(#I7,k,[I7[k].e,I7[k].f]))!=[[2,1],[6,1],[6,1]],error("7 decomposition"));
Ecm=ellinit([1,-1,0,-2,-1]);eplus=(-5+qq)/8;eminus=(-5-qq)/8;
if(Ecm.disc!=-343 || ellorder(Ecm,[2,-1])!=2,error("CM model"));
if(sum(k=1,2,subst(4*x^3-3*x^2-8*x-4,x,[eplus,eminus][k])!=0)>0,error("CM 2tors roots"));
for(k=1,#loc[1],if(idealval(B,eplus,loc[1][k])>=0||idealval(B,eminus,loc[1][k])<0,error("connected root tau0")));
for(k=1,#loc[2],if(idealval(B,eminus,loc[2][k])>=0||idealval(B,eplus,loc[2][k])<0,error("connected root tau1")));
print("PASS CM dyadic connected root e+ at tau=0 and e- at tau=1");
classes=[1,-1,qq,-qq];
for(j=1,#I7,
 if(sum(k=1,4,sum(l=k+1,4,sq7(I7[j],classes[k]/classes[l])))!=0,error("four classes distinct"));
 if(!sq7(I7[j],(2-eminus)/qq) || !sq7(I7[j],(2-eplus)/(-qq)),error("CM Kummer squareclasses"));
);
print("PASS elliptic CM local Kummer T gives q,-q in two coordinates");
V=vector(2,j,List());W=vector(2,j,List());
for(i=1,#LEFT,
 a=prod(k=1,#E,if(LEFT[i][k],nfbasistoalg(B,E[k]),1));
 pass=vector(2,j,sum(k=1,#loc[j],unc(loc[j][k],a))==#loc[j] && sum(k=1,#loc[3-j],idealval(B,a,loc[3-j][k])%2)==0);
 if(!pass[1]&&!pass[2],next);
 v=vector(#I7,j,sum(k=1,4,if(sq7(I7[j],a/classes[k]),k,0)));
 if(sum(j=1,#I7,v[j]<1||v[j]>4)>0,error("squareclass enum"));
 print("class index ",i," dyadic pass ",pass," p7 type indices ",v);
 for(j=1,2,if(pass[j],listput(V[j],i);if(sum(k=1,#I7,v[k]!=1 && v[k]!=5-j)==0,listput(W[j],i))));
);
if(vector(2,j,#V[j])!=[8,4]||vector(2,j,#W[j])!=[4,4],error("candidate counts"));
print("7-adic necessary filtered classes co1=",Vec(W[1])," co2=",Vec(W[2]));
print("PASS both orientations rank upper space size four");
}
