read("sigma.gp");
B0=-27*b;
PK=rnfpolredbest(F,x^3+B0,3);
Q0=subst(PK[1],x,z);rr0=Mod(subst(lift(PK[2]),x,z),Q0);xi=Mod(subst(lift(PK[3]),x,z),Q0);HB=bnfinit(Q0,1);
print(["H24",Q0,HB.sign,HB.cyc,HB.disc]);
