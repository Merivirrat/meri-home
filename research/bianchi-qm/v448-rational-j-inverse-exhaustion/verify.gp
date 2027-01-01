a;x;y;read("/tmp/v448-dim-input.gp");
{
for(g=1,#DATA,
 D=DATA[g][1];K=nfinit(a^2+D/4); b=Mod(a,K.pol); L=DATA[g][2];T=DATA[g][3];C=DATA[g][4];P=List();
 forprime(p=2,3000,Q=idealprimedec(K,p);for(j=1,#Q,V=Q[j];H=idealhnf(K,V);listput(P,[p^V.f,H[1,2],p,V])));
 P=vecsort(Vec(P),[1,2]);N=idealhnf(K,3);
 for(i=1,#T,for(j=i+1,#T,if(!sum(k=1,min(#T[i],#T[j]),if(P[k][3]!=3,T[i][k]!=T[j][k],0)),error("not separated at good primes"))));
 for(i=1,#C,
  r=C[i][1]; j0=C[i][2]; d=Mod(C[i][3],K.pol); kk=j0/(1728-j0); E=ellinit(subst(C[i][4],a,b),K);
  if(E.j!=j0||E[4]!=3*kk*d^2||E[5]!=2*kk*d^3,error("twist"));
  if(ellglobalred(E)[1]!=N,error("wrong conductor"));
  tr=vector(#T[r],k,ellap(E,P[k][4]));if(tr!=T[r],error("trace"));
  print(L[r]," conductor ",N," j ", j0," traces ",#tr," uniquely distinguished among ",#T," eigenlines");
 );
);
}
