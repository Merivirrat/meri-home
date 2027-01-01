a;
read("/tmp/v439-level-input.gp");
{
for(i=1,10,D=[15,20,23,24,31,35,39,40,47,51][i];B=if(D%4,1,0);C=if(B,(1+D)/4,D/4);K=nfinit(a^2-B*a+C);b=Mod(a,K.pol);S=eval(Str("S",D));old=0;new=0;newtame=0;
  for(j=1,#S,N=S[j][1];G=S[j][2];J=idealhnf(K,G[1][1]+G[1][2]*b);for(k=2,#G,J=idealadd(K,J,idealhnf(K,G[k][1]+G[k][2]*b)));
    if(idealnorm(K,J)!=N,error("ideal norm mismatch",D,j,N));
    F=idealfactor(K,J);fn=factor(N);o=sum(k=1,matsize(fn)[1],fn[k,2]==1)>0;c=sum(k=1,matsize(F)[1],F[k,2]==1)>0;
    d=sum(k=1,matsize(F)[1],F[k,1].p>=5&&F[k,2]!=2)>0;
    old+=o;new+=c;newtame+=(c||d);
  );
  print("PASS ",D," rows ",#S," old ",old," ideal ",new," tame ",newtame);
);
}
