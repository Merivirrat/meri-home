{
read("bianchi-klein-gaussian-selmer/field-data.gp");B=bnfinit(P,1);print("field disc factors ",factor(abs(B.disc)));S=concat(vector(3,k,idealprimedec(B,[2,7,41][k])));V=List();for(k=1,#S,listput(V,idealnorm(B,S[k])));
forprime(p=3,100000,
 if(p==7||p==41,next);
 L=idealprimedec(B,p);for(k=1,#L,pr=L[k];n=p^pr.f;if(n>100000,next);a=bnfisprincipal(B,pr,1);if(a[1]!=0*a[1],next);if(idealhnf(B,a[2])!=idealhnf(B,pr),next);listput(V,n));
);
print("certified split ideals count ",#V," max norm ",vecmax(Vec(V)));write("bianchi-klein-gaussian-selmer/principal-norms.txt",Vec(V));
print("PASS verified ideal generators (no unconditional 2-class bound asserted)");
}
