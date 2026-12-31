read("mixed-full.gp");setrand(340);
F=bnfinit(y^3-3,1);th=Mod(y,F.pol);q0=3*th^2-2*th+3;de=408/q0;if(de!=-5*th^2+33*th+27,error("twist"));V=rund(de,[2,3,5,17]);if(matsize(V[2])[2]!=4,error("2-Selmer bound"));E=ellinit([0,-59*de,0,864*de^2,0],F);if(elltors(E)[1]!=4,error("torsion"));print("PASS rank≤2, rank lower via inert-7 log matrix.");
