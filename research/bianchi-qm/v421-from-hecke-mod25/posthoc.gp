{
read("bianchi-from-hecke-mod25/constructed.gp");read("bianchi-from-hecke-mod25/family-E2-data.gp");
K=nfinit(y^2-y+1);ii=Mod(y,y^2-y+1);
read("bianchi-mod25-hecke-D3/family.gp");
E=ellinit(Model,K);ET=ellinit([0,0,0,A1,B1],K);
a=-E.c4/48;b=-E.c6/864;
if(E.j!=ET.j,error("j mismatch"));
d=(b/B1)/(a/A1);if(d^2!=a/A1 || d^3!=b/B1,error("not a twist"));
r=nfroots(K,x^2-d);if(#r!=2 || r[1]^2!=d,error("not K-isomorphic"));
print("exact short-model scaling factor ",r[1]);
if(ellglobalred(E)[1]!=ellglobalred(ET)[1],error("conductor mismatch"));
print("PASS constructed curve K-isomorphic to original synthetic E1 (posthoc only)");
}
