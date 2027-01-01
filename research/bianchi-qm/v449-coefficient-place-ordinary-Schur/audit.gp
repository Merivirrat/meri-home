a;x;read("bianchi-intrinsic-schur-all-ray/input.gp");read("/tmp/v449-remaining.gp");
{
n=0;m=0;G=Map();for(i=1,#REM,mapput(G,REM[i][1],REM[i][2]));
for(i=1,#ROWS,
 lab=ROWS[i][1];if(!mapisdefined(G,lab,&C),next);
 D=ROWS[i][2];N=ROWS[i][3];gg=ROWS[i][4];T=ROWS[i][5];K=nfinit(a^2-if(D%4,a,0)+if(D%4,(D+1)/4,D/4));b=Mod(a,K.pol);
 J=idealhnf(K,gg[1][1]+gg[1][2]*b);for(j=2,#gg,J=idealadd(K,J,idealhnf(K,gg[j][1]+gg[j][2]*b)));if(idealnorm(K,J)!=N,error("level"));
 P=List();forprime(p=2,1200,F=idealprimedec(K,p);for(j=1,#F,V=F[j];H=idealhnf(K,V);listput(P,[p^V.f,H[1,2],p,V])));P=vecsort(Vec(P),[1,2]);L=List();
 for(j=1,#C,
  p=C[j];F=idealprimedec(K,p);if(#F!=1,error("split"));
  e=idealval(K,J,F[1]);if(e==1,print(lab," ",p," STEINBERG");m++;next);
  if(e==0,idx=select(k->P[k][3]==p,vector(#T,k,k));if(#idx==1 && T[idx[1]]%p,print(lab," ",p," ORDINARY ",P[idx[1]][1]," ",T[idx[1]]);m++;next));listput(L,p);
 );
 if(!#L,n++);
);
print("EXCLUDED PRIME CANDIDATES ",m," EMPTY LABELS ",n);
}
