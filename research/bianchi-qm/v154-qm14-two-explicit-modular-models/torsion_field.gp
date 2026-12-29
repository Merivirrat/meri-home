models=[[109,-4/9,[[6601996184,-1520088296],[16451225616,-1870559904],[31111425660,383495460],[5023587520,1568183120],[-4235256690,299830110],[-625160004,-51831624],[26351339,-4068491]]],[989,-4/25,[[-6556343472,-1088017952],[20877924312,-853526688],[15338716470,-28163730],[3843222390,107523640],[-114287355,32624445],[-117785178,3080322],[-11629737,-290817]]]];

{for(k=1,2,
 D=models[k][1];t=models[k][2];co=models[k][3];Kpol=y^2+D;nf=nfinit(Kpol);
 b=[3,5][k];g=x^6+b^2*x^4-(b^2-16)*b^2*x^2-b^6;
 R=rnfequation(nf,g,1);P=R[1];we=R[2];nfabs=nfinit(P);
 if(poldegree(P)!=12||we^2!=-D,error("compositum"));
 xx=varhigher("X",variable(P));
 F=sum(i=1,7,(co[i][1]+co[i][2]*we)*xx^(i-1));
 rr=nfroots(nfabs,F);if(!#rr,error("no matching edge field"));
 if(subst(F,xx,rr[1])!=0,error("root"));
 Fk=sum(i=1,7,(co[i][1]+co[i][2]*Mod(y,Kpol))*x^(i-1));
 if(#nffactor(nf,Fk)[,1]!=1,error("not irreducible"));
 print("D=",D," t=",t," Pabs=",P," w=",we," root count=",#rr," explicit root=",rr[1]);
)}
