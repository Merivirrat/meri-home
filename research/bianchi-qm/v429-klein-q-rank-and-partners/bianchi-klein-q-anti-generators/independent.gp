{
read("bianchi-klein-q-anti-generators/flex-data.gp");read("bianchi-klein-q-anti-generators/fake-class.gp");D=poldisc(P);den=denominator(content(a));
found=0;
forprime(p=3,100000,
 if(D%p==0||pollead(P)%p==0||den%p==0,next);
 roots=polrootsmod(P,p);if(#roots<2,next);
 s=vector(#roots,j,kronecker(lift(subst(a,w,roots[j])),p));if(setsearch(Set(s),0),next);
 if(setsearch(Set(s),1)&&setsearch(Set(s),-1),print("witness rational prime ",p," roots and symbols ",[Vec(lift(roots)),s]);found=1;break);
);
if(!found,error("no distinguishing prime"));
print("PASS moved divisor squareclass not rational modulo squares, true rank lower 2 with triangle");
}
