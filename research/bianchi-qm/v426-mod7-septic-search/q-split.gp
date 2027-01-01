{
read("bianchi-mod7-axis-quartic/line-data.gp");
n=0;forprime(p=10^7,10^7+3000000,
 if(p%7!=1,next);r=polrootsmod(P8,p);if(#r!=8,next);
 print([p,0,Vec(lift(r))]);n++;if(n>=20,break);
);
if(n<15,error("split prime search"));
}
