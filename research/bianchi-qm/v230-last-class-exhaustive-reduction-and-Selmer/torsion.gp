read("data.gp");
for(Di=1,2,D=if(Di==1,-5,155);for(i=1,4,p=[11,13,17,37][i];F=Mod(1,p)*D*P;if(poldisc(F)==Mod(0,p),error("bad reduction"));Q=hyperellcharpoly(F);print([D,p,Q,subst(Q,x,1)])));
print("PASS");
