{
a=-5444825294699072604486991;b=-5762230698120181942688679676469651930;
E=ellinit([0,0,0,a,b]);f=elldivpol(E,7);P24=7^23*subst(f,x,x/7);
if(pollead(P24)!=1||denominator(P24)!=1,error("division model"));
xx=Mod(x/7,P24);ff=xx^3+a*xx+b;
x2=(xx^4-2*a*xx^2-8*b*xx+a^2)/(4*ff);
x3=((3*xx^2+a)*(x2-xx)+4*ff)^2/(4*ff*(x2-xx)^2)-xx-x2;
cp=charpoly(7*(xx+x2+x3),z);g=cp/gcd(cp,deriv(cp,z));g=g/pollead(g,z);
H8=subst(g,z,x);if(poldegree(H8)!=8||cp!=g^3||!polisirreducible(H8),error("line field"));
print("high curve octic coefficient maximum bit length ",logint(vecmax(vector(9,i,abs(polcoef(H8,i-1)))),2)+1);
read("bianchi-mod7-axis-quartic/line-data.gp");K=nfinit(subst(polredbest(P8),x,y));rt=nfroots(K,H8);
if(#rt!=1,error("expected unique degree8 field embedding"));if(subst(H8,x,rt[1])!=0,error("not exact root"));
print("PASS high conductor line field exact embedding in reference reduced octic");
write("bianchi-klein-q-chabauty/high-projective-data.gp","H8=",H8,";\nroot=",rt[1],";");
}
