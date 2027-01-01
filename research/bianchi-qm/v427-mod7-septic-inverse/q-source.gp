{
read("bianchi-mod7-septic/reduced-septics.gp");
P7=lift(f1);
write("bianchi-mod7-septic-inverse/line7.gp","P7=",P7,";");
n=0;
forprime(p=10^9,10^9+50000000,
 if(p%7!=1,next);
 ss=polrootsmod(y^2+7,p);if(#ss!=2,next);
 b1=polrootsmod(subst(P7,y,ss[1]),p);if(#b1!=7,next);
 b2=polrootsmod(subst(P7,y,ss[2]),p);if(#b2!=7,error("conjugate split mismatch"));
 print([p,lift(ss[1]),Vec(lift(b1)),lift(ss[2]),Vec(lift(b2))]);n++;
 if(n>=20,break);
);
if(n<10,error("not enough primes"));
}
