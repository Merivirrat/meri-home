{
read("bianchi-projective-quintic/vector-reduced.gp");
K=nfinit(y^2-y+1);ww=Mod(y,y^2-y+1);
if(P1!=P2,error("relative field mismatch"));
PP=P1;PPc=Polrev(vector(13,j,subst(lift(polcoef(PP,j-1)),y,1-ww)),x);
N=PP*PPc;for(j=1,25,if(polcoef(lift(polcoef(N,j-1)),1,y)!=0,error("norm not rational")));newP=Polrev(vector(25,j,polcoef(lift(polcoef(N,j-1)),0,y)),z);
if(poldegree(newP)!=24 || !polisirreducible(newP),error("absolute irreducibility"));
zz=Mod(z,newP);
iz=lift((zz^12+10*zz^10+35*zz^8+60*zz^6+55*zz^4+27*zz^2+5)/(9*zz^2));
if(Mod(iz,newP)^2-Mod(iz,newP)+1!=0,error("embedding"));
if(sum(j=1,13,subst(lift(polcoef(PP,j-1)),y,Mod(iz,newP))*zz^(j-1))!=0,error("relative embedding"));
if(subst(iz,z,-z)!=iz || subst(newP,z,-z)!=newP,error("involution"));
nf=nfinit(newP);if(nf.disc!=3^12*5^22*73^8,error("discriminant"));
write("bianchi-projective-quintic/field-input-from-hecke.gp","newP=",newP,";");
write("bianchi-projective-quintic/field-input-from-hecke.gp","iz=",iz,";");
print("PASS compact Paley vector-field input entirely from source Hecke packet");
}
