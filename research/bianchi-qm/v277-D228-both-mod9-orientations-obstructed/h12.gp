read("small.gp");B4=B0;p4=B4.pol;zz=Mod(z,p4);a4b=nuS^2;inputpol=x^3+a4b;PK=rnfpolredbest(B4,inputpol,3);Q0=subst(PK[1],x,y);wf=Mod(subst(lift(PK[2]),x,y),Q0);xt=Mod(subst(lift(PK[3]),x,y),Q0);HB=bnfinit(Q0,1);
emH(c)=subst(lift(c),z,wf);
if(xt^3+emH(a4b),error("root"));print(["2div",Q0,HB.cyc,HB.sign,HB.disc]);SF=concat(Vec(idealprimedec(B4,2)),Vec(idealprimedec(B4,3)));SH=concat(Vec(idealprimedec(HB,2)),Vec(idealprimedec(HB,3)));HS=bnfsunit(HB,SH);print(["S class",HS[5]]);print(["cert",bnfcertify(HB,1)]);

