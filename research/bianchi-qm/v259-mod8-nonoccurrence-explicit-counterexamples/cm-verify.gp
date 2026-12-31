default(parisizemax,200000000);
H=polclass(-43);if(H!=x+960^3,error("CM class polynomial"));j=-960^3;k=j/(1728-j);E=ellinit([3*k,2*k]);F=ellinit([27*k,54*k]);if(E.j!=j||F.j!=j||ellap(E,41)!=11||ellap(F,41)!=-11,error("CM model/trace"));if(valuation(E.disc,41)!=0||valuation(F.disc,41)!=0,error("bad reduction"));
h=x^3-x^2-17*x+38;if(!polisirreducible(h)||poldisc(h)!=-43*13^2||#polrootsmod(h,41)!=3,error("cubic"));
print(["CM polynomial",H,"trace",ellap(E,41),ellap(F,41),"cubic disc and roots",poldisc(h),polrootsmod(h,41)]);
print("PASS independent exact class polynomial and local traces");
