x;y;read("bianchi-D184-D376-inverse/source.gp");
KERN(v,m)={my(P=select(i->v[i]!=0,vector(#v,i,i))[1],I=matid(#v));if(gcd(v[P],m)!=1,error("pivot"));for(j=1,#v,if(j!=P,I[P,j]=-lift(Mod(v[j]/v[P],m))));I[P,P]=m;mathnf(I)};
{
for(ii=1,2,D=[184,376][ii];BK=bnfinit(y^2+D/4,1);K=BK.nf;if(!bnfcertify(BK),error("base class cert"));TAR=select(v->v[1]==D,ROWS);NT=#TAR[1][4];T=TAR[1][4];
 P2=idealprimedec(K,2);P3=idealprimedec(K,3);if(#P2!=1||P2[1].f!=1||P2[1].e!=2||#P3!=1||P3[1].f!=2,error("local degree"));
 if(BK.no%3==0,error("base C3 unram possibility"));
 M=idealmul(K,idealpow(K,P2[1],5),P3[1]);R0=bnrinit(BK,M,1);print("D ",D," class ",BK.cyc," quadratic modulus ",idealnorm(K,M)," ray ",R0.cyc);H=[[]];for(j=1,#R0.cyc,A=List();for(k=1,#H,for(v=0,if(R0.cyc[j]%2==0,1,0),listput(A,concat(H[k],v))));H=Vec(A));H=select(v->sum(j=1,#v,v[j])!=0,H);
 OR=List();forprime(q=2,2000,F=idealprimedec(K,q);for(j=1,#F,P=F[j];listput(OR,[q^P.f,q,P])));OR=vecsort(Vec(OR),[1,2])[1..NT];
 for(k=1,#OR,if(OR[k][2]!=2&&OR[k][2]!=3,for(j=1,#TAR,if(TAR[j][4][k]%2,error("not even target")))));
 TOT=0;REM=List();
 for(jj=1,#H,
   Q=bnrclassfield(R0,KERN(H[jj],2),1);RN=rnfinit(K,Q,1);B=bnfinit(RN.polabs,1);L=B.nf;if(!bnfcertify(B),error("quartic class cert",D,Q));if(L.zk!=nfinit(RN).zk,error("absolute nf basis mismatch"));
   F=idealprimedec(L,2);M=idealhnf(L,1);for(j=1,#F,M=idealmul(L,M,F[j]));
   R=bnrinit(B,M,1);C=[[]];for(j=1,#R.cyc,A=List();for(k=1,#C,for(v=0,if(R.cyc[j]%3==0,2,0),listput(A,concat(C[k],v))));C=Vec(A));C=select(v->sum(j=1,#v,v[j])!=0,C);nc=#C;TOT+=nc;
   if(#C,
     A0=rnfeltreltoabs(RN,Mod(y,K.pol));AUT=nfgaloisconj(L);SIG=select(g->g!=x&&nfgaloisapply(L,g,A0)==A0,Vec(AUT));if(#SIG!=1,error("relative involution"));sig=SIG[1];ACT=matrix(#R.cyc,#R.cyc,i,j,0);
     for(j=1,#R.cyc,ACT[,j]=bnrisprincipal(R,nfgaloisapply(L,sig,R.gen[j]),0));
     C=select(v->sum(j=1,#v,(sum(i=1,#v,v[i]*ACT[i,j])+v[j])%3!=0)==0,C);
   );anti=#C;k=1;last=0;
   while(k<=#OR&&#C,
     q=OR[k][1];p=OR[k][2];h=k;while(h<#OR&&OR[h+1][1]==q,h++);if(p==2||p==3,k=h+1;next);
     J=vector(h-k+1,i,rnfidealprimedec(RN,OR[k+i-1][3]));E=vector(#J,i,if(#J[i]==2,vector(2,j,Vec(bnrisprincipal(R,J[i][j],0))%3),[]));
     /* If the stored final norm is one member of a split pair, allow either
        member; all full pairs have even trace at both. */
     if(k==h && #idealprimedec(K,p)==2,
       QQ=idealprimedec(K,p);J=vector(2,i,rnfidealprimedec(RN,QQ[i]));E=vector(2,i,if(#J[i]==2,vector(2,j,Vec(bnrisprincipal(R,J[i][j],0))%3),[]));
       C=select(v->sum(i=1,#E,#E[i]==0||sum(j=1,#E[i],sum(k0=1,#v,v[k0]*E[i][j][k0])%3!=0)==0)>=1,C)
     ,C=select(v->sum(i=1,#E,sum(j=1,#E[i],sum(k0=1,#v,v[k0]*E[i][j][k0])%3!=0))==0,C));
     if(#C==0,last=[q,p]);k=h+1;
   );
   print("D ",D," sign ",H[jj]," relpol ",Q," absdisc ",L.disc," ray ",R.cyc," cubic ",nc," anti ",anti," remaining ",#C," cut ",last);
   if(#C,listput(REM,[Q,C]));
 );
 print("D ",D," sign fields ",#H," total cubic chars ",TOT," residual S3 survivors ",#REM," ",Vec(REM));
);
}
