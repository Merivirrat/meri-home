read("mestre2.gp");
K=bnfinit(y^2-y+46,1); a=Mod(y,K.pol);w=2*a-1;
F=sum(i=1,7,(co[i][1]+co[i][2]*w)*x^(i-1));
disc=poldisc(F);print("disc norm factor ",factor(abs(norm(disc))));print("disc factor ",idealfactor(K,disc));print("Cl ",K.cyc," cert ",bnfcertify(K));
SS=idealfactor(K,disc)[,1]~;
su=bnfsunit(K,SS);
print("Sclass ",su[5]," unit basis ",su[1]);
