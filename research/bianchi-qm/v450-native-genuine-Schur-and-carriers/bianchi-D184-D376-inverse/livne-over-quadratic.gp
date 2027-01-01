x;y;
SB(K,S)={my(U=bnfsunit(K,S),G=concat(U[1],concat(K.fu,[K.tu[2]])),C=U[5],M,e,J,R);
 if(#C[2],M=matconcat(vector(#S,i,bnfisprincipal(K,S[i],0)));
 for(i=1,#C[2],n=C[2][i];if(n%2,next);J=idealpow(K,C[3][i],n);e=matsolvemod(M,K.cyc~,-bnfisprincipal(K,J,0));if(type(e)=="t_INT",error("no solution"));for(j=1,#S,J=idealmul(K,J,idealpow(K,S[j],e[j])));R=bnfisprincipal(K,J,1);if(R[1]!=0,error("not principal"));v=nfbasistoalg(K,R[2]);if(idealhnf(K,v)!=idealhnf(K,J),error("principal mismatch"));G=concat(G,[v]));
 );G};
read("bianchi-D184-D376-inverse/source.gp");KERN(v,m)={my(P=select(i->v[i]!=0,vector(#v,i,i))[1],I=matid(#v));for(j=1,#v,if(j!=P,I[P,j]=-lift(Mod(v[j]/v[P],m))));I[P,P]=m;mathnf(I)};
{
D=376;BK=bnfinit(y^2+D/4,1);K=BK.nf;if(!bnfcertify(BK),error("K cert"));TAR=select(v->v[1]==D,ROWS);NT=#TAR[1][4];
M=idealmul(K,idealpow(K,idealprimedec(K,2)[1],5),idealprimedec(K,3)[1]);R0=bnrinit(BK,M,1);H=[[]];
for(j=1,#R0.cyc,A=List();for(k=1,#H,for(v=0,if(R0.cyc[j]%2==0,1,0),listput(A,concat(H[k],v))));H=Vec(A));H=select(v->sum(j=1,#v,v[j])!=0,H);
OR=List();forprime(q=2,2000,F=idealprimedec(K,q);for(j=1,#F,P=F[j];HNF=idealhnf(K,P);listput(OR,[q^P.f,HNF[1,2],P])));OR=vecsort(Vec(OR),[1,2])[1..NT];
for(jj=1,#H,Q=bnrclassfield(R0,KERN(H[jj],2),1);RN=rnfinit(K,Q,1);B=bnfinit(RN.polabs,1);L=B.nf;if(!bnfcertify(B),error("L cert"));if(L.zk!=nfinit(RN).zk,error("basis mismatch"));
 S=concat(idealprimedec(L,2),idealprimedec(L,3));G=SB(B,S);d=#G;MON=select(m->hammingweight(m)<=3,vector(2^d-1,j,j));rmax=#MON;LIST=List();PR=List();VEC=List();rk=0;inert=List();
 for(k=1,#OR,P=OR[k][3];q=OR[k][1];if(P.p==2||P.p==3,next);F=rnfidealprimedec(RN,P);if(#F==1,listput(inert,k));
  for(jj0=1,#F,W=F[jj0];q1=W.p^W.f;mp=nfmodprinit(L,W);v=vector(d,j,nfmodpr(L,G[j],mp)^((q1-1)/2)!=1);w=vector(#MON,j,prod(h=1,d,if(bittest(MON[j],h-1),v[h],1)))~;
    listput(VEC,v);A=concat(Vec(LIST),[w]);z=matrank(Mat(A)*Mod(1,2));if(z>rk,listput(LIST,w);listput(PR,[k,q,OR[k][2],W.f/P.f,v]);rk=z);
  );
 );
 print("sign ",H[jj]," rel ",Q," cl ",B.cyc," Scl ",bnfsunit(B,S)[5][2]," d ",d," distinct ",#Set(Vec(VEC))," rank ",rk,"/",rmax);
 if(rk==rmax,print("SUCCESS selected ",Vec(PR)," inert nonzero witnesses ",select(k->TAR[1][4][k]!=0,Vec(inert))));
);
}
