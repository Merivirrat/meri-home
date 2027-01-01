{
read("bianchi-mod7-septic-inverse/gaussian-line7.gp");
n=0;
forprime(p=10^12,10^12+50000000,
 if(p%28!=1,next);
 ys=polrootsmod(y^2+1,p);ss=polrootsmod(z^2+7,p);
 for(j=1,2,
  rr=ys[j];b1=polrootsmod(subst(subst(P7,y,rr),z,ss[1]),p);if(#b1!=7,next);
  b2=polrootsmod(subst(subst(P7,y,rr),z,ss[2]),p);if(#b2!=7,error("conjugate split mismatch"));
  print([p,lift(rr),lift(ss[1]),Vec(lift(b1)),lift(ss[2]),Vec(lift(b2))]);n++;break;
 );
 if(n>=35,break);
);
if(n<20,error("not enough primes"));
}
