x;y;
SB(K,S)={my(U=bnfsunit(K,S),G=concat(U[1],concat(K.fu,[K.tu[2]])),C=U[5],M,e,J,R);
 if(#C[2],M=matconcat(vector(#S,i,bnfisprincipal(K,S[i],0)));
 for(i=1,#C[2],n=C[2][i];if(n%2,next);J=idealpow(K,C[3][i],n);e=matsolvemod(M,K.cyc~,-bnfisprincipal(K,J,0));if(type(e)=="t_INT",error("no solution"));for(j=1,#S,J=idealmul(K,J,idealpow(K,S[j],e[j])));R=bnfisprincipal(K,J,1);if(R[1]!=0,error("not principal"));v=nfbasistoalg(K,R[2]);if(idealhnf(K,v)!=idealhnf(K,J),error("principal mismatch"));G=concat(G,[v]));
 );G};
read("bianchi-D184-D376-inverse/source.gp");
{
for(ii=1,2,D=[184,376][ii];K=bnfinit(y^2+D/4,1);if(!bnfcertify(K),error("K cert"));TAR=select(v->v[1]==D,ROWS);NT=#TAR[1][4];S=concat(idealprimedec(K,2),idealprimedec(K,3));G=SB(K,S);d=#G;
 print("D ",D," S basis ",G," class ",K.cyc," Sclass ",bnfsunit(K,S)[5][2]," d ",d);
 MON=select(m->hammingweight(m)<=3,vector(2^d-1,j,j));rmax=#MON;
 OR=List();forprime(q=2,2000,F=idealprimedec(K,q);for(j=1,#F,P=F[j];H=idealhnf(K,P);listput(OR,[q^P.f,H[1,2],P])));OR=vecsort(Vec(OR),[1,2])[1..NT];
 LIST=List();PR=List();VEC=List();rk=0;
 for(k=1,#OR,P=OR[k][3];q=OR[k][1];if(P.p==2||P.p==3,next);mp=nfmodprinit(K,P);v=vector(d,j,nfmodpr(K,G[j],mp)^((q-1)/2)!=1);
  w=vector(#MON,j,prod(h=1,d,if(bittest(MON[j],h-1),v[h],1)))~;
  listput(VEC,v);H=concat(Vec(LIST),[w]);z=matrank(Mat(H)*Mod(1,2));if(z>rk,listput(LIST,w);listput(PR,[k,q,OR[k][2],v]);rk=z);
 );
 print("D ",D," distinct frob ",#Set(Vec(VEC))," noncubic rank ",rk,"/",rmax," selected ",Vec(PR));
 print("D ",D," kernel ",matker(Mod(1,2)*Mat(Vec(LIST))~));
);
}
