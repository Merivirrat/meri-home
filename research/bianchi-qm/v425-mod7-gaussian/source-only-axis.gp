reconstruct(c)={
 my(r=lift(c),u=[r,0]~);
 u-=round((bst~*u)/(bst~*bst))*b2;
 u-=round((b1~*u)/(b1~*b1))*b1;
 if((u[1]+wint*u[2]-r)%Md,error("CRT mismatch"));
 if(u[1]^2+u[2]^2>Bd^2,error("CRT size"));
 Mod(u[1]+u[2]*y,y^2+1)
};
cols(M,v)=matrix(matsize(M)[1],#v,i,j,M[i,v[j]]);
{
read("bianchi-mod7-gaussian/line-data.gp");
K=nfinit(y^2+1);ii=Mod(y,y^2+1);P8K=Polrev(vector(9,j,Mod(polcoef(P8,j-1),y^2+1)),x);
read("bianchi-mod7-axis-quartic/axis-group-data.gp");
read("bianchi-mod7-gaussian/block-data.gp");
if(poldisc(P8K)!=-7*Mod(discroot,y^2+1)^2,error("sign field"));
B0=1;while(B0^8<=sum(i=0,7,(abs(polcoef(polcoef(P8,i),0,y))+abs(polcoef(polcoef(P8,i),1,y)))*B0^i),B0*=2);
Zb=16*B0^3;
cmax=vecmax(vector(441,i,max(abs(P56[(i-1)\21+1,(i-1)%21+1]),abs(T56[(i-1)\21+1,(i-1)%21+1]))));
Bd=3*441*cmax*Zb^82+(1+Zb)^42;
print("line root bound ",B0," axis root bound ",Zb," arithmetic numerator bound bits ",logint(Bd,2)+1);
Md=1;Wcrt=Mod(0,1);C=vector(43,j,Mod(0,1));AC=matrix(21,21,i,j,Mod(0,1));BC=AC;
nps=0;CP=matrix(2,15,i,j,Mod(0,1));MomP=matrix(21,3,i,j,Mod(0,1));MomM=MomP;nonzeroP=0;nonzeroM=0;selP=[];selM=[];
smallbound=210*cmax*16*B0^5;
if(21*24*smallbound^4>Bd || 21*Zb^41*smallbound>Bd,error("small basis bound"));
mon=List();for(aa=0,4,for(bb=0,4-aa,listput(mon,[aa,bb,4-aa-bb])));mon=Vec(mon);
forprime(p=10^12,10^12+200000000,
 if(p%28!=1,next);
 for(emb=1,2,
 rr=polrootsmod(y^2+1,p)[emb];roots8=polrootsmod(subst(P8,y,rr),p);if(#roots8!=8,next);
 dr=subst(discroot,y,rr);if(dr==0,next);
 labs=select(v->sum(j=1,#blockdesign,prod(h=1,4,roots8[v[blockdesign[j][h]]]))==subst(blockvalue,y,rr),blockcosets);
 if(#labs!=1,next);
 lab=labs[1];bet=vector(8,j,roots8[lab[j]]);
 delta=prod(j=2,8,prod(i=1,j-1,bet[j]-bet[i]));
 sq0=delta/dr;if(sq0^2!=-7,error("bad sign marking"));
 rv=vector(21,k,sum(i=1,8,bet[i]^2*(bet[axisC[k][i]]-bet[axisI[k][i]])));
 if(#Set(concat(rv,-rv))!=42,next);
 Pol42=prod(i=1,21,x^2-rv[i]^2);
 MP=matrix(21,21,i,j,rv[i]^(2*j-1));
 AP=MP~*P56*MP;BP=7/sq0*(MP~*T56*MP);
 SM=matrix(21,9,i,j,sum(k=1,8,my(c=k,d=k);for(h=1,(j-1)%3+1,c=axisC[i][c];d=axisI[i][d]);bet[k]^((j-1)\3+2)*(bet[c]-bet[d])));
 VP0=(7*P56-sq0*T56)*SM;VM0=(7*P56+sq0*T56)*SM;
 if(#selP==0,
  print("small ranks at ",p," ",matrank(VP0)," ",matrank(VM0));
  if(matrank(VP0)<3 || matrank(VM0)<3,next);
  for(k=1,2,MM=if(k==1,VM0,VP0);cur=[];for(j=1,9,if(matrank(cols(MM,concat(cur,[j])))>#cur,cur=concat(cur,[j]));if(#cur==3,break));if(k==1,selM=cur,selP=cur));
  print("chosen compact basis columns minus/plus ",selM," ",selP);
 );
 VP=cols(VP0,selP);VM=cols(VM0,selM);
 if(matrank(VP)==3,nonzeroP=1);if(matrank(VM)==3,nonzeroM=1);
 pMom=MP~*VP;mMom=MP~*VM;
 for(i=1,21,for(j=1,3,MomP[i,j]=chinese(MomP[i,j],pMom[i,j]);MomM[i,j]=chinese(MomM[i,j],mMom[i,j])));
 for(k=1,2,VV=if(k==1,VM,VP);for(j=1,15,aa=mon[j][1];bb=mon[j][2];cc=mon[j][3];
  val=Mod(4!/(aa!*bb!*cc!),p)*sum(i=1,21,VV[i,1]^aa*VV[i,2]^bb*VV[i,3]^cc);
  CP[k,j]=chinese(CP[k,j],val)));
 for(i=1,43,C[i]=chinese(C[i],polcoef(Pol42,i-1)));
 for(i=1,21,for(j=1,21,AC[i,j]=chinese(AC[i,j],AP[i,j]);BC[i,j]=chinese(BC[i,j],BP[i,j])));
 Md*=p;Wcrt=chinese(Wcrt,rr);nps++;
 print("prime ",p," i=",lift(rr)," CRT bits ",logint(Md,2)+1);
 break
 );
 if(Md>100*Bd^2,break);
);
if(Md<=100*Bd^2,error("need more split primes"));
if(!nonzeroP || !nonzeroM,error("small bases not independent"));
wint=lift(Wcrt);LL=[Md,-wint;0,1];LL=LL*qflll(LL);b1=LL[,1];b2=LL[,2];bst=b2-b1*(b1~*b2)/(b1~*b1);
P42=Polrev(vector(43,j,reconstruct(C[j])),x);
if(poldegree(P42)!=42 || pollead(P42)!=1 || subst(P42,x,-x)!=P42,error("axis polynomial"));
if(matsize(nffactor(K,P42))[1]!=1,error("relative axis irreducibility"));
AA=matrix(21,21,i,j,reconstruct(AC[i,j]));BB=matrix(21,21,i,j,reconstruct(BC[i,j]));
print("reconstruction complete ",nps," primes, P42 degree ",poldegree(P42));
write("bianchi-mod7-gaussian/axis-control-data.gp","P42=",P42,";");
write("bianchi-mod7-gaussian/axis-control-data.gp","AA=",AA,";");
write("bianchi-mod7-gaussian/axis-control-data.gp","BB=",BB,";");
write("bianchi-mod7-gaussian/axis-control-data.gp","MomP=",matrix(21,3,i,j,reconstruct(MomP[i,j])),";");
write("bianchi-mod7-gaussian/axis-control-data.gp","MomM=",matrix(21,3,i,j,reconstruct(MomM[i,j])),";");
write("bianchi-mod7-gaussian/axis-control-data.gp","CP=",matrix(2,15,i,j,reconstruct(CP[i,j])),";");
write("bianchi-mod7-gaussian/axis-control-data.gp","mons=",mon,";");
write("bianchi-mod7-gaussian/axis-control-data.gp","selP=",selP,"; selM=",selM,";");
print("PASS GAUSSIAN SOURCE ONLY exact degree42 field, projector moments and independent compact bases");
}
