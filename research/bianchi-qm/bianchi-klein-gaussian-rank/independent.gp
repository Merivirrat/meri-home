x;y;z;s;t;w;
{
read("bianchi-klein-gaussian-rank/flex-data.gp");read("bianchi-klein-gaussian-rank/fake-class.gp");
dp=lcm(concat(vector(poldegree(P,t)+1,k,vector(2,l,denominator(polcoef(polcoef(P,k-1,t),l-1,w))))));da=lcm(concat(vector(poldegree(a,t)+1,k,vector(2,l,denominator(polcoef(polcoef(a,k-1,t),l-1,w))))));
found=0;
forprime(p=5,100000,
 if(p%4!=1||dp%p==0||da%p==0,next);
 RR=lift(polrootsmod(w^2+1,p));
 for(j=1,#RR,ii=RR[j];PP=subst(P,w,ii);AA=subst(a,w,ii);
 PP=Mod(1,p)*PP;AA=Mod(1,p)*AA;if(poldisc(PP)==0,next);
 roots=polrootsmod(PP,p);if(#roots<2,next);
 ss=vector(#roots,k,kronecker(lift(subst(AA,t,roots[k])),p));if(setsearch(Set(ss),0),next);
 if(setsearch(Set(ss),1)&&setsearch(Set(ss),-1),print("witness Gaussian split prime ",p," i=",ii," roots and symbols ",[Vec(lift(roots)),ss]);found=1;break);
 );if(found,break);
);
if(!found,error("no distinguishing prime"));
print("PASS moved Gaussian divisor squareclass not scalar modulo squares, rank lower 2 with triangle");
}
