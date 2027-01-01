\\ Odd place: parity of valuation and residual square symbol after removing uniformizer.
oddvec(pr,a)={my(v=idealval(B,a,pr),pi=nfbasistoalg(B,pr[2]),R);if(idealval(B,pi,pr)!=1,error("uniformizer"));R=nfmodpr(B,a/pi^v,nfmodprinit(B,pr));if(R==0,error("valuation normalization"));[v%2,if(R^((pr.p^pr.f-1)/2)==1,0,1)]~};
\\ Dyadic squareclass complete modulo pr^(2e+1); use finite unit group logarithm.
evenvec(pr,a,bid)={my(v=idealval(B,a,pr),pi=nfbasistoalg(B,pr[2]),e,l);if(idealval(B,pi,pr)!=1,error("uniformizer"));e=ideallog(B,a/pi^v,bid);l=select(k->bid.cyc[k]%2==0,vector(#bid.cyc,k,k));concat([v%2]~,vector(#l,k,e[l[k]]%2)~)};
{
read("bianchi-klein-gaussian-selmer/field-data.gp");read("bianchi-klein-gaussian-selmer/units-data.gp");read("bianchi-klein-gaussian-selmer/left.gp");B=nfinit(P);D=idealprimedec(B,2);tau=(1+Mod(q,P))/2;
loc=vector(2,j,select(pr->idealval(B,[tau,tau-1][j],pr)>0,D));
if(vecsort(vector(#loc[1],k,loc[1][k].e))!=[2,12]||vecsort(vector(#loc[2],k,loc[2][k].e))!=[6,8],error("dyadic partition"));
p0=select(pr->pr.e==2,loc[1])[1];p1=select(pr->pr.e==8,loc[2])[1];O7=idealprimedec(B,7);O41=idealprimedec(B,41);if(#O7!=1||O7[1].e!=14||#O41!=4,error("odd partition"));
E=vector(#U,k,Mod(U[k],P));OD=concat(O7,O41);L=matrix(2*#OD,#E,i,j,0);
for(k=1,#OD,for(i=1,#E,v=oddvec(OD[k],E[i]);L[2*k-1,i]=v[1];L[2*k,i]=v[2]));
print("odd local test matrix rows ",matsize(L)[1]);
BID=[idealstar(B,idealpow(B,p0,2*(p0.e)+1),2),idealstar(B,idealpow(B,p1,2*(p1.e)+1),2)];PR=[p0,p1];
EV=vector(2,j,my(b=BID[j],pr=PR[j]);gu=evenvec(pr,-3,b);if(gu==0*gu,error("unram class trivial"));A=matrix(#gu,#E,i,k,0);for(k=1,#E,A[,k]=evenvec(pr,E[k],b));[Mod(A,2),Mod(gu,2)]);
print("dyadic complete local squareclass dimensions ",vector(2,j,matsize(EV[j][1])[1]));
L=Mod(L,2);
V=vector(2,j,List());W=List();
for(i=1,#LEFT,
 a=Mod(LEFT[i]~,2);v=L*a;
 if(v[1]||v[2],next); \\ 7-adic class square
 if(sum(k=1,#O41,if(O41[k].e==7,v[2*k+1]!=0||v[2*k+2]!=0,v[2*k+1]!=0))>0,next);
 listput(W,i);
 ev=vector(2,j,EV[j][1]*a);
 un=vector(2,j,ev[j]==0*ev[j]||ev[j]==EV[j][2]);
 if(un[1]&&ev[2][1]==0,listput(V[1],i));
 if(un[2],listput(V[2],i));
);
print("odd-place survivors ",#W);
print("partial dyadic local upper space sizes ",#V[1]," ",#V[2]);
write("bianchi-klein-gaussian-selmer/local-data.gp","SUR1=",Vec(V[1]),";\nSUR2=",Vec(V[2]),";");
print("PASS exact local squareclass matrices, global basis completeness remains conditional");
}
