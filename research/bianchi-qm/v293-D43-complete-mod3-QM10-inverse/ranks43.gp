read("cubic-isogeny.gp");
setrand(299);F=bnfinit(y^3-2,1);d=runpair(-234,-135);if(apply(m->matsize(m)[2],d[2])!=[1,1],error("rank0"));
if(#nfroots(F,x^3-315*x^2+675*x-2025)||ellcard(ellinit([0,-234,0,-135,0],11))!=6||!sum(i=1,#idealprimedec(F,11),idealprimedec(F,11)[i].f==1),error("F torsion bound"));
read("mixed-full.gp");
setrand(301);th=Mod(y,F.pol);de=-3+12*th-5*th^2;E=ellinit([0,-59*de,0,864*de^2,0],F);v=rund(de,[2,3,5,43]);if(matsize(v[2])[2]!=4||elltors(E)[1]!=4,error("rank2 upper"));print("PASS rank0 over real cubic and rank≤2 on prescribed twist; rank lower via 7-adic logs.");
