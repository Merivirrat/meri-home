\\ reduce actual a to a small squareclass representative using Hensel depth.
small(pr,a,pi)={my(v=idealval(B,a,pr),r,aa);aa=a/pi^(v-v%2);r=nfbasistoalg(B,nfeltreduce(B,aa,idealpow(B,pr,2*(pr.e)+1+v%2)));if(idealval(B,r,pr)!=v%2||idealval(B,aa/r-1,pr)<2*(pr.e)+1,error("bad squareclass reduction"));r};
\\ local squareclass coordinate for integral-unit filtration generator.
locvec(pr,a,bid)={my(e=ideallog(B,a,bid),l=select(k->bid.cyc[k]%2==0,vector(#bid.cyc,k,k)));Mod(vector(#l,k,e[l[k]]%2)~,2)};
{
read("bianchi-klein-gaussian-selmer/field-data.gp");read("bianchi-klein-gaussian-selmer/units-data.gp");read("bianchi-klein-gaussian-selmer/left.gp");read("bianchi-klein-gaussian-selmer/local-data.gp");B=nfinit(P);D=idealprimedec(B,2);tau=(1+Mod(q,P))/2;
loc=vector(2,j,select(pr->idealval(B,[tau,tau-1][j],pr)>0,D));PR=[select(pr->pr.e==12,loc[1])[1],select(pr->pr.e==6,loc[2])[1]];
E=vector(#U,k,Mod(U[k],P));
for(j=1,2,pr=PR[j];pi=nfbasistoalg(B,pr[2]);if(idealval(B,pi,pr)!=1,error("uniformizer"));
 bid=idealstar(B,idealpow(B,pr,2*(pr.e)+1),2);
 BB=List();M=matrix(sum(k=1,#bid.cyc,bid.cyc[k]%2==0),0);for(i=8,2*(pr.e),a=1+pi^i;v=locvec(pr,a,bid);new=matconcat([M,v]);if(matrank(new)>matrank(M),M=new;listput(BB,small(pr,a,pi))));
 S=if(j==1,SUR1,SUR2);K=matrix(#E,#S,i,k,LEFT[S[k]][i]);basis=lift(matimage(Mod(K,2)));r=matsize(basis)[2];
 if(2^r!=#S,error("candidate not vector space"));
 A=matrix(#BB,r,i,k,0);W=vector(r,k,small(pr,prod(i=1,#E,if(basis[i,k],E[i],1)),pi));
 print("co",j," conductor test local basis ",#BB," global basis ",r);
 for(i=1,#BB,for(k=1,r,v=nfhilbert(B,W[k],BB[i],pr);if(v!=1&&v!=-1,error("hilbert"));A[i,k]=(1-v)/2);print("row ",i," rank ",matrank(Mod(A,2))));
 A=Mod(A,2);K0=lift(matker(A));Z=lift(Mod(basis*K0,2));
 L=matrix(#E,0);output=List();for(i=1,#S,aa=Mod(LEFT[S[i]]~,2);if(matrank(Mod(matconcat([Z,lift(aa)]),2))==matsize(Z)[2],listput(output,S[i])));
 print("co",j," surviving conditional rank upper dim ",matsize(Z)[2]," classes ",#output);if(2^matsize(Z)[2]!=#output,error("output dimension"));
 write("bianchi-klein-gaussian-selmer/conductor-fast-data.gp","CS",j,"=",Vec(output),";");
);
print("PASS exact necessary wild conductor constraints, conditional S-class completeness");
}
