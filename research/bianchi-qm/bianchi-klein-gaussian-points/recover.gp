{
read("bianchi-klein-gaussian-points/newj.gp");K=bnfinit(w^2+1,1);ii=Mod(w,K.pol);jj=Mod(newj,K.pol);
if(!bnfcertify(K),error("base field certificate"));
E=ellminimalmodel(ellinit(ellfromj(jj),K));E0=ellminimalmodel(ellinit([0,0,0,-2-ii,-1-ii],K));
ff=idealfactor(K,7*E.disc*E0.disc);S=vector(matsize(ff)[1],k,ff[k,1]);g=[ii];
for(k=1,#S,A=bnfisprincipal(K,S[k],1);if(A[1]!=[]~,error("class group"));u=nfbasistoalg(K,A[2]);if(idealhnf(K,u)!=idealhnf(K,S[k]),error("prime generator"));g=concat(g,[u]));
print("squareclass generators ",g);
C=vector(2^#g,k,prod(j=1,#g,if(bittest(k-1,j-1),g[j],1)));
forprime(p=5,100000,
 if(p==7||p%4!=1,next);
 for(j=1,2,pr=idealprimedec(K,p)[j];if(idealval(K,E.disc,pr)||idealval(K,E0.disc,pr),next);
 a=ellap(E,pr);b=ellap(E0,pr);if((a*a-b*b)%7,error("projective trace squares"));
 mp=nfmodprinit(K,pr);C=select(d->(if(nfmodpr(K,d,mp)^((p-1)/2)==1,a,-a)-b)%7==0,C);
 if(#C==1,print("unique correction at ",p," ",j," d=",C[1]);break);
 );if(#C==1,break);
);
if(#C!=1,error("twist ambiguity"));
d=C[1];EE=ellminimalmodel(ellinit([0,0,0,-d^2*E.c4/48,-d^3*E.c6/864],K));if(EE.j!=jj,error("j"));
N=ellglobalred(EE)[1];print("new model ",Vec(EE)[1..5]," conductor ",N," norm ",idealnorm(K,N)," factors ",idealfactor(K,N));
n=0;
forprime(p=5,10000,if(p==7||p%4!=1,next);for(j=1,2,pr=idealprimedec(K,p)[j];if(idealval(K,EE.disc,pr)||idealval(K,E0.disc,pr),next);
 if((ellap(EE,pr)-ellap(E0,pr))%7,error("signed mod7 mismatch"));n++));
print("signed heldout good split primes ",n);
write("bianchi-klein-gaussian-points/newcurve.gp","Anew=",liftall(Vec(EE)[1..5]),";");
print("PASS actual Gaussian direct congruent curve reconstruction");
}
