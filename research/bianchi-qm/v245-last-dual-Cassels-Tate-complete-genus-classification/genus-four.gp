K=y^2-y+8; a=Mod(y,K); d=2*a-1;
R=x^3-2042280*x+1099699848; S=40824*x-35231112;
f=R+d*S; fc=R-d*S;
if(f!=x^3+(81648*a-2083104)*x-70462224*a+1134930960,error("E model"));
if(gcd(f,fc)!=1||poldisc(f)==0||poldisc(fc)==0,error("branch collision"));
T=R^2+31*S^2;if(f*fc!=T||poldegree(T)!=6||poldisc(T)==0,error("genus two quotient"));
print("PASS two monic smooth cubics with disjoint finite branch loci; genus-four fiber product");
print(T);
