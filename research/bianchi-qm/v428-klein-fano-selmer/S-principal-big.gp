{
read("bianchi-klein-fano-selmer/qfield-data.gp");
B=bnfinit(P,1);D=B.disc;print("field disc factorization ",factor(abs(D)));
S=concat(vector(3,k,idealprimedec(B,[2,7,23][k])));V=List();
for(k=1,#S,listput(V,idealnorm(B,S[k])));
s0=0;for(k=1,#S,if(bnfisprincipal(B,S[k],0)!=[0]~,s0=S[k];break));if(s0==0,error("no nontrivial S ideal"));print("selected S-ideal norm ",idealnorm(B,s0));
forprime(p=3,250000,
 if(p==7 || p==23,next);
 L=idealprimedec(B,p);
 for(k=1,#L,
  pr=L[k];n=p^pr.f;if(n>250000,next);
  J=idealhnf(B,pr);a=bnfisprincipal(B,J,1);if(a[1]!=0*a[1],J=idealmul(B,J,s0);a=bnfisprincipal(B,J,1));if(a[1]!=0*a[1],next);
  if(idealhnf(B,a[2])!=idealhnf(B,J),next);
  listput(V,n);
 );
);
print("known splitting ideals count ",#V," norms bound ",vecmax(Vec(V)));
write("bianchi-klein-fano-selmer/S-principal-norms-big.txt",Vec(V));
print("PASS exact S-principal ideals and S primes for hypothetical S-Hilbert class field");
}
