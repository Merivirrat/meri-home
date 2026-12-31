K=bnfinit(z^2-z+11,1);a=Mod(z,K.pol);
AA=-81*a-378;BB=-972*a-2322;E=ellinit([AA,BB],K);
c4=-AA/27;c6=-BB/54;del=c4^3-c6^2;
Ealt=ellinit([108/del,432*c6/del^2],K);
print(["E direct",AA,BB,E.j]); print(["reverse at (1:0)",Ealt[4],Ealt[5],Ealt.j]);Ealt=ellminimalmodel(Ealt);print(["reverse minimal",Ealt[1..5],Ealt.j]);print(["reverse conductor",ellglobalred(Ealt)[1],idealfactor(K,ellglobalred(Ealt)[1])]);print(["direct conductor",ellglobalred(E)[1]]);
F4=rnfpolredbest(K,3*x^4+6*Ealt[4]*x^2+12*(Ealt[5])*x-Ealt[4]^2,3);
print(F4);
