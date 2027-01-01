{
read("bianchi-mod7-gaussian/line-data.gp");
count=0;
forprime(p=10^12,10^12+50000000,
 if(p%4!=1 || p%7!=1,next);
 for(j=1,2,r=polrootsmod(y^2+1,p)[j];
  pp=subst(P8,y,r);roots=polrootsmod(pp,p);if(#roots!=8,next);
  print([p,lift(r),Vec(lift(roots))]); count++;
 );
 if(count>=10,break);
);
if(count<3,error("not enough"));
}
