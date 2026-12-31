s='s; t=s^2-5;
f=t^3*(s^2+2*s-10)*x^6-4*t^3*(3*s+4)*x^5+15*t^2*(3*s^2+2*s+2)*x^4-40*t^2*s*x^3+15*t*(-3*s^2+2*s-2)*x^2-4*t*(3*s-4)*x-(s^2-2*s-10);
d=poldisc(f,x);print(factor(d));print(["degree",poldegree(d,s)]);
ratio=d/((s^2-5)^15*(5*s^2+2)^4);if(poldegree(numerator(ratio),s)>0||poldegree(denominator(ratio),s)>0||!ratio,error("disc identity"));print(["constant",ratio]);print("PASS");
