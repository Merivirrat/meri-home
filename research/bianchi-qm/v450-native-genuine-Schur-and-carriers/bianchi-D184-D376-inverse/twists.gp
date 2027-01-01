x;y;
SB(K,S)={my(U=bnfsunit(K,S),G=concat(U[1],concat(K.fu,[K.tu[2]])),C=U[5],M,e,J,R);
 if(#C[2],M=matconcat(vector(#S,i,bnfisprincipal(K,S[i],0)));
 for(i=1,#C[2],n=C[2][i];if(n%2,next);J=idealpow(K,C[3][i],n);e=matsolvemod(M,K.cyc~,-bnfisprincipal(K,J,0));if(type(e)=="t_INT",error("no solution"));for(j=1,#S,J=idealmul(K,J,idealpow(K,S[j],e[j])));R=bnfisprincipal(K,J,1);if(R[1]!=0,error("not principal"));v=nfbasistoalg(K,R[2]);if(idealhnf(K,v)!=idealhnf(K,J),error("principal mismatch"));G=concat(G,[v]));
 );G};
read("bianchi-D184-D376-inverse/source.gp");
{
for(ii=1,2,D=[184,376][ii];K=bnfinit(y^2+D/4,1);a=Mod(y,K.pol);if(!bnfcertify(K),error("K cert"));
 R=select(v->v[1]==D,ROWS);NT=#R[1][4];OR=List();forprime(p=2,1500,P=idealprimedec(K,p);for(j=1,#P,H=idealhnf(K,P[j]);listput(OR,[p^P[j].f,H[1,2],p,P[j]])));OR=vecsort(Vec(OR),[1,2])[1..NT];
 for(jj=1,3,J=[64/9,85184/3,-873722816/59049][jj];z=J/(1728-J);E0=ellinit([3*z,2*z]);if(E0.j!=J,error("j"));d0=E0.disc;PP=Set(concat([2,3],concat(Vec(factor(abs(numerator(d0)))[,1]),Vec(factor(denominator(d0))[,1]))));
 S=List();for(k=1,#PP,P=idealprimedec(K,PP[k]);for(h=1,#P,listput(S,P[h])));S=Vec(S);G=SB(K,S);
 if(#G>18,error("too many twists",#G));print("D ",D," j ",J," rational S ",PP," S rank ",#G," masks ",2^#G);
 matches=List();
 for(mask=0,2^#G-1,d=prod(k=1,#G,G[k]^bittest(mask,k-1));E=ellinit([3*z*d^2,2*z*d^3],K);N=ellglobalred(E)[1];nn=idealnorm(K,N);if(nn!=9&&nn!=81,next);if(N!=idealhnf(K,if(nn==9,3,9)),error("unexpected conductor ideal"));
  T=vector(#OR,k,ellap(E,OR[k][4]));
  for(k=1,#R,if(R[k][3]!=nn,next);if(T!=R[k][4],next);
   A=E;print("MATCH ",D," ",R[k][2]," j ",J," mask ",mask," twist ",lift(d)," short ",Vec(A)[1..5]);
   listput(matches,[R[k][2],mask,lift(d),Vec(A)[1..5]]);
  );
 );
 print("finished ",D," j ",J," matches ",#matches);
 write("bianchi-D184-D376-inverse/models.gp","DATA",D,"_",jj,"=",Vec(matches),";");
 );
);
}
