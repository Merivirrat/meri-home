{
ii=Mod(y,y^2+1);a=-2-ii;b=-1-ii;E=ellinit([0,0,0,a,b]);
f=elldivpol(E,7);P24=7^23*subst(f,x,x/7);
xx=Mod(x/7,P24);ff=xx^3+a*xx+b;
x2=(xx^4-2*a*xx^2-8*b*xx+a^2)/(4*ff);
x3=((3*xx^2+a)*(x2-xx)+4*ff)^2/(4*ff*(x2-xx)^2)-xx-x2;
cp=charpoly(7*(xx+x2+x3),x);g=cp/gcd(cp,deriv(cp,x));g=g/pollead(g,x);
P8=g;
if(poldegree(P8)!=8 || cp!=P8^3 || denominator(lift(P8))!=1,error("line polynomial"));
nf=nfinit(y^2+1);if(matsize(nffactor(nf,P8))[1]!=1,error("not irreducible"));
rt=nfroots(nf,x^2+poldisc(P8)/7);if(#rt!=2,error("squareclass -7"));
r5=Mod(2,5);r29=Mod(12,29);
E5=ellinit([r5*0,0,0,-2-r5,-1-r5]);E29=ellinit([r29*0,0,0,-2-r29,-1-r29]);
tr5=ellap(E5);tr29=ellap(E29);
if(kronecker(5,7)!=-1 || (tr29^2-4*29)%7!=0 || (tr29^2-4*29)%49==0,error("projective image"));
print("P8=",lift(P8));print("odd determinant at p5, unipotent at p29, irreducible relative line polynomial -> PGL2(F7)");
print("square root divisor ",lift(rt[1]));
write("bianchi-mod7-gaussian/line-data.gp","P8=",lift(P8),";");
write("bianchi-mod7-gaussian/line-data.gp","discroot=",lift(rt[1]),";");
print("PASS genuine Q(i) reference degree8 field");
}
