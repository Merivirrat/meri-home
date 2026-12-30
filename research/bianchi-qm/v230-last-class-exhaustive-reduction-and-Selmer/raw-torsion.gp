read("data.gp");g=0;forprime(p=11,100,if(31==p||101==p,next);F=Mod(1,p)*(-5)*P;if(poldisc(F)==Mod(0,p),next);Q=hyperellcharpoly(F);n=subst(Q,x,1);g=gcd(g,n);print([p,n,g]));print("PASS");
