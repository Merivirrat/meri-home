F=25*x^6-58*x^3+25;
assert(a)=if(!a,error("assertion failed"));
{forprime(p=7,11,
 f=Mod(1,p)*F;assert(poldegree(gcd(f,deriv(f)))==0);
 P=hyperellcharpoly(f);
 n=p+1+polcoef(P,3); j=subst(P,x,1);
 print(p," characteristic polynomial ",P," #C ",n," #J ",j);
 if(p==7,assert(n==4&&j==36),assert(j==135))
)}
print("J(Q) rank zero from ranks.gp; rational torsion injects at p=7 (no 7-primary by p=11).");
print("Exactly four Q points: (0,±5) and the two rational points at infinity.");
