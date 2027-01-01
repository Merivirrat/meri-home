unc(pr,a)=nfislocalpower(B,pr,a,2)||nfislocalpower(B,pr,-3*a,2);
{
read("bianchi-klein-fano-selmer/qfield-data.gp");read("bianchi-klein-fano-selmer/qleft.gp");
B=bnfinit(P,1);S=concat(vector(3,j,idealprimedec(B,[2,7,23][j])));U=bnfsunit(B,S);E=concat(concat(B.fu,[B.tu[2]]),U[1]);
D=idealprimedec(B,2);tau=Mod((1+q)/2,P);if(tau^2-tau+2!=0,error("tau"));
loc=vector(2,j,select(pr->idealval(B,[tau,tau-1][j],pr)>0,D));
print("dyadic places partition ",vector(2,j,vector(#loc[j],k,[loc[j][k].e,loc[j][k].f])));if(vecsort(vector(2,j,#loc[j]))!=[3,3],error("partition"));
for(j=1,2,if(sum(k=1,#loc[j],nfislocalpower(B,loc[j][k],-3,2))!=0,error("unram square")));
\\ dyadic necessary condition (one of two etale). Also at p23 inertia odd.
V=vector(2,j,List());VV=List();W=List();
for(i=1,#LEFT,
 a=prod(k=1,#E,if(LEFT[i][k],E[k],1));
 pass=vector(2,j,sum(k=1,#loc[j],unc(loc[j][k],a))==#loc[j] && sum(k=1,#loc[3-j],idealval(B,a,loc[3-j][k])%2)==0);
 for(j=1,2,if(pass[j],listput(V[j],i)));
 if(pass[1]||pass[2],listput(VV,i));
 if(sum(k=1,#S,if(S[k].p==23,idealval(B,a,S[k])%2,0))==0,listput(W,i));
);
print("dyadic etale alternatives sizes ",#V[1]," ",#V[2]," union ",#VV);print("dyadic survivors ",Vec(V[1])," ",Vec(V[2]));
print("p23 unramified necessary condition survivors ",#W);
for(j=1,2,print("combined alternative ",j," size ",#setintersect(Set(Vec(V[j])),Set(Vec(W)))));
print("PASS exact local necessary tests on supplied complete S-class basis");
}
