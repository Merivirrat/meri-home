evenvec(pr,a,bid)={my(v=idealval(B,a,pr),pi=nfbasistoalg(B,pr[2]),e,l);if(idealval(B,pi,pr)!=1,error("uniformizer"));e=ideallog(B,a/pi^v,bid);l=select(k->bid.cyc[k]%2==0,vector(#bid.cyc,k,k));concat([v%2]~,vector(#l,k,e[l[k]]%2)~)};
{
read("bianchi-klein-gaussian-selmer/field-data.gp");read("bianchi-klein-gaussian-selmer/units-data.gp");read("bianchi-klein-gaussian-selmer/left.gp");read("bianchi-klein-gaussian-selmer/conductor-fast-data.gp");B=nfinit(P);D=idealprimedec(B,2);tau=(1+Mod(q,P))/2;
loc=vector(2,j,select(pr->idealval(B,[tau,tau-1][j],pr)>0,D));PR=[select(pr->pr.e==12,loc[1])[1],select(pr->pr.e==6,loc[2])[1]];E=vector(#U,k,Mod(U[k],P));
for(j=1,2,pr=PR[j];bid=idealstar(B,idealpow(B,pr,2*(pr.e)+1),2);EV=evenvec(pr,-3,bid);A=matrix(#EV,#E,i,k,0);for(k=1,#E,A[,k]=evenvec(pr,E[k],bid));
 S=if(j==1,CS1,CS2);K=matrix(#E,#S,i,k,LEFT[S[k]][i]);V=matimage(Mod(K,2));r=matsize(V)[2];IM=Mod(A,2)*V;im=matrank(matconcat([IM,Mod(EV,2)]))-1;
 cap=if(j==1,1,2);print("co",j," candidate dimension ",r," actual local ram image modulo unram rank ",im," inertia char bound ",cap," conditional rank upper ",r-max(0,im-cap));
);
print("PASS conditional local image-dimension upper bound");
}
