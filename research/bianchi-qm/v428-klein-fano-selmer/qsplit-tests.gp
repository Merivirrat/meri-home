den(T)=if(type(T)=="t_POL",lcm(vector(poldegree(T)+1,k,den(polcoef(T,k-1)))),denominator(T));
{
read("bianchi-klein-fano-selmer/qfield-data.gp");read("bianchi-mod7-septic/reduced-septics.gp");read("bianchi-mod7-septic/q-resolvent.gp");
K=nfinit(base1);B=bnfinit(P,1);BK=bnfinit(base1,1);if(!bnfcertify(BK),error("base field units and class"));if(r!=x,error("relative root expression"));
S=concat(vector(3,k,idealprimedec(B,[2,7,23][k])));Sk=concat(vector(3,k,idealprimedec(BK,[2,7,23][k])));
US=bnfsunit(B,S);U=concat(concat(B.fu,[B.tu[2]]),US[1]);if(#U!=B.sign[1]+B.sign[2]+#S,error("unit rank"));
for(k=1,#U,ff=idealfactor(B,U[k]);for(j=1,matsize(ff)[1],if(!setsearch(Set(S),ff[j,1]),error("outside S unit support"))));
print("input units ",#U," provisional S-class (not used as certificate) ",US[5][1]);
Q=Mod(y,base1);F7=subst(AA,y,Q);G7=subst(BB,y,Q);F7=(F7-Q*G7/7)/2;
R=rnfpolredbest(K,F7,1);if(R[1]!=f1,error("relative reduction mismatch"));raw=R[2];
U=vector(#U,k,lift(U[k]));
for(k=1,#U,if(poldegree(U[k],x)>13,error("unit basis polynomial")));
\\ Norm-one exact linear map in base S-unit coordinates.
UK=bnfunits(BK,Sk);N=matrix(#UK[1],#U,i,j,0);
for(k=1,#U,
  n=polresultant(f1,U[k],x);c=bnfisunit(BK,n,UK);if(#c!=#UK[1],error("base S norm"));
  N[,k]=c;
);
N=Mod(N,2);KN=lift(matker(N));print("exact norm kernel dim ",matsize(KN)[2]);
write("bianchi-klein-fano-selmer/qnorm-kernel.gp","KN=",KN,";");
\\ Source unmarked octic; sample ONLY completely split primes, orient q sign by root marking.
read("bianchi-mod7-axis-quartic/line-data.gp");E8=P8;
forprime(p=300,10000,
 if(den(liftall(raw))%p==0 || den(q)%p==0,next);
 ooo=polrootsmod(E8,p);if(#ooo!=8,next);
 rr=polrootsmod(P,p);if(#rr!=14,next);
 ok=1;for(k=1,#U,if(den(U[k])%p==0,ok=0));if(!ok,next);
 rows=vector(14,j,
  a=rr[j];s=subst(q,x,a);if(s^2+7!=0,error("q root"));
  th=substvec(liftall(raw),[x,y],[a,s]);v=vector(#U,k,if(kronecker(lift(subst(U[k],x,a)),p)==1,0,1));
  if(sum(k=1,#U,subst(U[k],x,a)==0)>0,error("zero residue unit"));
  [lift(a),lift(s),lift(th),v]
 );
 print("split ",[p,Vec(lift(ooo)),rows]);
);
print("PASS split prime squareclass test data");
}
