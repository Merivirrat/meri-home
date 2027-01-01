x;a;BK=bnfinit(a^2-a+229,1);K=BK.nf;RN=rnfinit(K,x^2+5,1);
B=bnfinit(RN.polabs,1);L=B.nf;if(!bnfcertify(B),error("class cert"));
if(L.zk!=nfinit(RN).zk,error("absolute integral basis mismatch"));
print("absolute ",L.pol," discr ",L.disc," class ",B.clgp);
M=idealhnf(L,1);
for(i=1,2,p=[2,3][i];F=idealprimedec(L,p);for(j=1,#F,P=F[j];e=P.e;f=P.f;n=if(p==2,1,e+e\2+1);M=idealmul(L,M,idealpow(L,P,n));print("modulus prime ",[p,e,f,n])));
R=bnrinit(B,M,1);print("ray modulus norm ",idealnorm(L,M)," invariants ",R.cyc);
read("bianchi-D915-residual/target.gp");
ORD=List();forprime(q=2,500,F=idealprimedec(K,q);for(j=1,#F,P=F[j];listput(ORD,[q^P.f,q,P])));ORD=vecsort(Vec(ORD),[1,2])[1..#T];
{
H=[[]];for(i=1,#R.cyc,E=List();for(j=1,#H,for(k=0,if(R.cyc[i]%3==0,2,0),listput(E,concat(H[j],k))));H=Vec(E));H=select(v->sum(i=1,#v,v[i])!=0,H);
print("nontrivial cubic characters ",#H);k=1;
while(k<=#T,
 q=ORD[k][1];p=ORD[k][2];h=k;while(h<#T&&ORD[h+1][1]==q,h++);
 if(p==2||p==3,k=h+1;next);
 J=vector(h-k+1,i,rnfidealprimedec(RN,ORD[k+i-1][3]));
 E=vector(#J,i,if(#J[i]==2,vector(2,j,Vec(bnrisprincipal(R,J[i][j],0))%3),[]));
 /* For K primes inert in L, the S3 trace parity is 0. For a split K
    prime the two L Frobenius characters must both be nontrivial or
    both trivial; this necessary condition may be used before imposing
    any anti-invariance. At split rational primes compare unordered pair. */
 H0=#H;TT=vecsort(T[k..h]%2);
 H=select(v->my(Z=vector(#E,i,if(#E[i]==0,0,my(u=sum(j=1,#v,v[j]*E[i][1][j])%3!=0,w=sum(j=1,#v,v[j]*E[i][2][j])%3!=0);if(u==w,u,2))));vecsort(Z)==TT,H);
 print(q," parity ",TT," cubic candidates ",H0," -> ",#H);
 k=h+1;
);
print("surviving exponents before anti-invariance ",H);
A0=rnfeltreltoabs(RN,Mod(a,K.pol));AUT=nfgaloisconj(L);SIG=select(g->g!=x&&nfgaloisapply(L,g,A0)==A0,Vec(AUT));if(#SIG!=1,error("quadratic involution"));sig=SIG[1];
ACT=matrix(#R.cyc,#R.cyc,i,j,0);
for(j=1,#R.cyc,V=bnrisprincipal(R,nfgaloisapply(L,sig,R.gen[j]),0);ACT[,j]=V);
print("involution on ray group ",ACT);
H=select(v->sum(j=1,#v,(sum(i=1,#v,v[i]*ACT[i,j])+v[j])%3!=0)==0,H);
print("surviving anti-invariant exponents ",H);
if(#H!=2||H[1]+H[2]!=vector(#R.cyc,i,if(H[1][i]==0,0,3)),error("not unique inverse pair"));
/* Exactly one cyclic cubic kernel over L is left; no actual degree12
   defining polynomial is needed. The actual elliptic control's S3
   splitting field has the same verified parity. */
write("bianchi-D915-residual/cubic-data.gp","LPOL=",L.pol,";\nRAYCYC=",R.cyc,";\nANTI=",H,";");
}
