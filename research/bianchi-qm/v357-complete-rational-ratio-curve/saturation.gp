F=nfinit(y^3-3);r=Mod(y,F.pol);E=ellinit([0,-234,0,-135,0],F);P=[(14579*r^2+23158*r+30915)/363,(743529*r^2+1181058*r+2078573)/3993];if(!ellisoncurve(E,P),error("point"));
for(i=1,3,l=[2,3,9][i];test=ellisdivisible(E,P,l,&Q);if(test!=(l==3),error("unexpected division"));if(test&&ellmul(E,Q,l)!=P,error("failed preimage"));print([l,test,if(test,Q,[])]));
for(i=1,2,p=[7,11][i];f=Mod(1,p)*(-27*x^6+138*x^3-243);if(poldisc(f)==0,error("bad point count"));print([p,subst(hyperellcharpoly(f),x,1)]));
