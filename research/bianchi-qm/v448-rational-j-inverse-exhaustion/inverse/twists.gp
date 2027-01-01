a;x;y;
SB(K,S)={my(U=bnfsunit(K,S),G=concat(U[1],concat(K.fu,[K.tu[2]])),C=U[5],M,e,J,R);
 if(#C[2],M=matconcat(vector(#S,i,bnfisprincipal(K,S[i],0)));
 for(i=1,#C[2],n=C[2][i];if(n%2,next);J=idealpow(K,C[3][i],n);e=matsolvemod(M,K.cyc~,-bnfisprincipal(K,J,0));if(type(e)=="t_INT",error("no solution"));for(j=1,#S,J=idealmul(K,J,idealpow(K,S[j],e[j])));R=bnfisprincipal(K,J,1);if(R[1]!=0,error("not principal"));v=nfbasistoalg(K,R[2]);if(idealhnf(K,v)!=idealhnf(K,J),error("principal mismatch"));G=concat(G,[v])));G};
read("/tmp/v448-fake-input.gp");
{
for(gi=1,#GROUPS,gi0=GROUPS[gi][1];D=GROUPS[gi][2];js=GROUPS[gi][3];T=GROUPS[gi][4];B=if(D%4,1,0);K=bnfinit(a^2-B*a+if(B,(1+D)/4,D/4),1);if(!bnfcertify(K),error("class"));b=Mod(a,K.pol);
 P=List();forprime(p=2,3000,Q=idealprimedec(K,p);for(j=1,#Q,V=Q[j];H=idealhnf(K,V);listput(P,[p^V.f,H[1,2],p,V])));P=vecsort(Vec(P),[1,2])[1..200];
 J=vector(#T,r,my(Z=subst(T[r][3],a,b),I0=idealhnf(K,Z[1]));for(j=2,#Z,I0=idealadd(K,I0,idealhnf(K,Z[j])));if(idealnorm(K,I0)!=T[r][2],error("level norm"));I0);
 FOUND=Set([]);
 for(ji=1,#js,jj=js[ji];kk=jj/(1728-jj);E0=ellinit([3*kk,2*kk]);N0=ellglobalred(E0)[1];F=factor(2*N0*prod(r=1,#T,T[r][2]))[,1];S=concat(vector(#F,j,idealprimedec(K,F[j])));G=SB(K,S);if(#G>12,print("CAP group ",gi0," j ",jj," squareclasses ",#G);next);
  print("group ",gi0," class ",K.cyc," j ",jj," rank ",#G," N0 ",N0);
  for(k=0,2^#G-1,d=prod(j=1,#G,if(bittest(k,j-1),Mod(lift(G[j]),K.pol),1));E=ellinit([3*kk*d^2,2*kk*d^3],K);
   CAND=vector(#T,r,r);for(r=1,min(12,#T[1][4]),t=ellap(E,P[r][4]);CAND=select(v->r<=#T[v][4]&&T[v][4][r]==t,CAND);if(!#CAND,break));if(!#CAND,next);
   N=ellglobalred(E)[1];CAND=select(v->J[v]==N,CAND);if(!#CAND,next);
   for(r=13,#T[1][4],t=ellap(E,P[r][4]);CAND=select(v->r<=#T[v][4]&&T[v][4][r]==t,CAND);if(!#CAND,break));
   for(v=1,#CAND,z=CAND[v];FOUND=setunion(FOUND,[T[z][1]]);print("HIT ",T[z][1]," j ",jj," d ",lift(d)," model ",liftall(E[1..5])));
  );
  if(#FOUND==#T,break);
 );
 print("GROUP ",gi0," hits ",#FOUND,"/",#T," unresolved ",setminus(Set(vector(#T,r,T[r][1])),FOUND));
);
}
