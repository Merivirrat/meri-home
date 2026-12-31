P=y^6-11*y^3-24;NF=nfinit(P);print("sextic factors over root field ",apply(poldegree,Vec(nffactor(NF,x^6-286/243*x^3+1/9)[,1])));
Fh=y^3-3;Fk=81*y^3-243*y-286;print("disc classes ",apply(g->core(poldisc(g)),[Fh,Fk]), " irreducible ",[polisirreducible(Fh),polisirreducible(Fk)]);
