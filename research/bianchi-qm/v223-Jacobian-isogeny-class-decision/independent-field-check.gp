default(parisizemax,1000000000);
P=[x^6-x^5+5*x^4-8*x^3+7*x^2-9*x+9,x^6-121*x^3+4040,x^6-2*x^5-21*x^4+45*x^3+594*x^2-2857*x+3550,x^6-3*x^3+72,x^6-x^5+10*x^4-21*x^3+18*x^2-15*x+9,x^6-10*x^3+261];
for(i=1,#P,p=P[i];if(!polisirreducible(p),error("not irreducible"));print([i,polgalois(p),nfsubfields(p),poldisc(p)]);if(#nfsubfields(p,3),error("cubic")));
print("PASS");
