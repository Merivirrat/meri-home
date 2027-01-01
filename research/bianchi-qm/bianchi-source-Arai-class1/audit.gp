x;a;
read("/tmp/v442-arai-input.gp");
SQ(d,p)={if(!d,return(0));e=valuation(d,p);if(e%2,return(0));u=d/p^e;if(p==2,u%8==1,issquare(Mod(u,p)))};
PT(t,q,m)={my(u=lift(Mod(x,x^2-t*x+q)^m));2*polcoef(u,0,x)+t*polcoef(u,1,x)};
{
for(i=1,4,D=[19,43,67,163][i];K=bnfinit(a^2-a+(1+D)/4);if(!bnfcertify(K)||K.no!=1,error("class group",D));b=Mod(a,K.pol);S=eval(Str("S",D));OR=List();M=Map();
 forprime(p=2,3000,P=idealprimedec(K,p);for(j=1,#P,listput(OR,[p^(P[j].f),p,#P==2])));OR=vecsort(Vec(OR))[1..100];
 for(j=1,#OR,q=OR[j][2];if(!OR[j][3]||mapisdefined(M,q),next);P=idealprimedec(K,q)[1];R=bnfisprincipal(K,P,1);beta=nfbasistoalg(K,R[2]);if(idealhnf(K,beta)!=idealhnf(K,P)||norm(beta)!=q,error("principal generator",D,q));t0=trace(beta);mapput(M,q,[PT(t0,q,12),q^4*PT(t0,q,4),2*q^6]));
 le=0;ar=0;NO=List();maxg=[0,0,0];pu=Set([]);
 for(j=1,#S,N=S[j][2];G=subst(S[j][3],a,b);J=idealhnf(K,G[1]);for(k=2,#G,J=idealadd(K,J,idealhnf(K,G[k])));if(idealnorm(K,J)!=N,error("norm",D,j));
   F=idealfactor(K,J);if(sum(k=1,matsize(F)[1],F[k,2]==1||(F[k,1].p>=5&&F[k,2]!=2)),le++;next);
   T=S[j][4];g=[0,0,0];pr=List();
   for(k=1,min(#T,#OR),q=OR[k][1];p=OR[k][2];t=T[k];if(N%p==0,next);if(t*t>4*q,error("Hasse"));
     listput(pr,[q,p,t]);if(!OR[k][3],next);cc=mapget(M,q);tr=PT(t,q,12);g=vector(3,z,gcd(g[z],tr-cc[z]));
   );
   if(!vecprod(g),error("zero gcd",D,j));maxg=vector(3,z,max(maxg[z],g[z]));
   C=Set(select(p->kronecker(-D,p)!=1,[2,3,5,7,D]));
   for(z=1,3,F=factor(g[z]);if(prod(k=1,matsize(F)[1],F[k,1]^F[k,2])!=g[z]||sum(k=1,matsize(F)[1],!isprime(F[k,1])),error("factor"));
    for(k=1,matsize(F)[1],r=F[k,1];if(r>7&&kronecker(-D,r)==-1&&(z!=2||r%3==1)&&(z!=3||r%4==1),C=setunion(C,[r]))));
   pu=setunion(pu,C);
   left=select(r->sum(l=1,#pr,pr[l][2]!=r&&SQ(pr[l][3]^2-4*pr[l][1],r))==0,C);
   if(#left>=2,listput(NO,[S[j][1],left,g]),ar++);
 );
 print("PASS D",D," scope ",#S," level ",le," arithmetic ",ar," max gcds ",maxg," candidate union ",pu," residual ",Vec(NO));
);
}
