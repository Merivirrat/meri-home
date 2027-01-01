{
E=ellinit([0,0,0,-1,1]);a=-1;b=1;
if(ellap(E,5)!=-2 || ellap(E,79)!=-6,error("unexpected control traces"));
if(((-6)^2-4*79)%7!=0 || ((-6)^2-4*79)%49==0,error("order7"));
f=elldivpol(E,7);P24=7^23*subst(f,x,x/7);
if(pollead(P24)!=1 || denominator(P24)!=1 || !polisirreducible(P24),error("division poly"));
xx=Mod(x/7,P24);
a=-1;ff=xx^3+a*xx+b;
x2=(xx^4-2*a*xx^2-8*b*xx+a^2)/(4*ff);
x3=((3*xx^2+a)*(x2-xx)+4*ff)^2/(4*ff*(x2-xx)^2)-xx-x2;
r=7*(xx+x2+x3);
cp=charpoly(r,z);
g=cp/gcd(cp,deriv(cp,z));g=g/pollead(g,z);
if(poldegree(g)!=8 || cp!=g^3 || !polisirreducible(g),error("line field"));
P8=subst(g,z,x);if(denominator(P8)!=1,error("not integral"));
print("P8=",P8);
write("bianchi-mod7-axis-quartic/line-data.gp","P8=",P8,";");
print("PASS actual degree8 line polynomial of full-projective reference");
}
