x;a;
read("/tmp/v441-arai-input.gp");
SQ(d,p)={if(!d,return(0));e=valuation(d,p);if(e%2,return(0));u=d/p^e;if(p==2,u%8==1,issquare(Mod(u,p)))};
{
for(i=1,4,D=[20,23,31,47][i];h=[2,3,3,5][i];BS=[[2,5,11,13,17,19,31,71],[5,7,11,17,23],[3,11,13,17,23,31],[5,11,23,47]][i];
 B=if(D%4,1,0);C=if(B,(1+D)/4,D/4);K=bnfinit(a^2-B*a+C);if(!bnfcertify(K)||K.no!=h,error("class number",D));b=Mod(a,K.pol);S=eval(Str("S",D));OR=List();
 forprime(p=2,3000,P=idealprimedec(K,p);for(j=1,#P,listput(OR,[p^(P[j].f),p,#P==2])));OR=vecsort(Vec(OR))[1..100];
 hist=Map();n=0;extra=Set([]);unres=0;maxg=0;
 for(j=1,#S,N=S[j][2];G=subst(S[j][3],a,b);J=idealhnf(K,G[1]);for(k=2,#G,J=idealadd(K,J,idealhnf(K,G[k])));if(idealnorm(K,J)!=N,error("norm",D,j));
   F=idealfactor(K,J);if(sum(k=1,matsize(F)[1],F[k,2]==1),next);
   T=S[j][4];g=0;pr=List();
   for(k=1,min(#T,#OR),q=OR[k][1];p=OR[k][2];t=T[k];if(N%p==0,next);if(t*t>4*q,error("Hasse"));
    listput(pr,[q,p,t]);if(!OR[k][3],next);
    u=lift(Mod(x,x^2-t*x+q)^(12*h));tr=2*polcoef(u,0,x)+t*polcoef(u,1,x);
    g=gcd(g,tr-2*q^(6*h));
   );
   if(!g,error("zero gcd",D,j));
   maxg=max(maxg,g);mapput(hist,g,if(mapisdefined(hist,g),mapget(hist,g)+1,1));F=factor(g);if(prod(k=1,matsize(F)[1],F[k,1]^F[k,2])!=g||sum(k=1,matsize(F)[1],!isprime(F[k,1])),error("factor"));
   C=BS;for(k=1,matsize(F)[1],r=F[k,1];if(r>7&&r%4==1&&kronecker(-D,r)==-1,C=setunion(Set(C),[r]);if(!setsearch(Set(BS),r),extra=setunion(extra,[r]))));
   left=0;for(k=1,#C,r=C[k];if(sum(l=1,#pr,pr[l][2]!=r&&SQ(pr[l][3]^2-4*pr[l][1],r))==0,left++));
   if(left>=2,error("not excluded",D,j,left));n++;
 );
 print("PASS D",D," exact ideals and independent Frobenius powers ",n," max gcd ",maxg," distribution ",Mat(hist)," extra ",extra);
);
}
