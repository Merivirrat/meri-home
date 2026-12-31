p0=x^2+2*x+28;q0=9*x^2-6*x+28;f0=-2*(51*x^2-2*x+26);
if((2*x+54)^2-f0!=106*p0||(2*x-50/3)^2-f0!=106*q0/9,error("identities"));
print("P(-27), Q(25/3), Res(P,Q), discriminants: ",[subst(p0,x,-27),subst(q0,x,25/3),polresultant(p0,q0),poldisc(p0),poldisc(q0)]);
B=bnfinit(x^2+53,1);if(!bnfcertify(B)||B.cyc!=[6],error("classgroup"));print("classes above 3: ",vector(2,i,bnfisprincipal(B,idealprimedec(B,3)[i],0)));
{pc=0;forprime(p=1,10^6,if(p%3180!=1697,next);if(p%4!=1||kronecker(-212,p)!=1||kronecker(-p,5)!=-1||kronecker(-p,3)!=1||quaddisc(-p)!=-4*p||quadclassunit(-4*p).cyc==[],error("progression",p));pc++);print("progression primes <= 1e6 passing local signs: ",pc);}
