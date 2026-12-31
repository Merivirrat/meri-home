read("point-direct.gp");
p4=F0.pol;B4=bnfinit(p4,1);a4b=bu;xr=varhigher("X",z);inputpol=x^3+a4b;PK=rnfpolredbest(B4,inputpol,3);Q0=subst(PK[1],x,y);wf=Mod(subst(lift(PK[2]),x,y),Q0);xt=Mod(subst(lift(PK[3]),x,y),Q0);HB=bnfinit(Q0,1);
emb(t)=subst(lift(t),z,wf);
if(xt^3+emb(a4b)||subst(p4,z,wf),error("cubic field"));print(["H12",Q0,HB.sign,HB.cyc,HB.disc]);
SGS=[2,3,43];SF=concat(apply(p->Vec(idealprimedec(B4,p)),SGS));SH=concat(apply(p->Vec(idealprimedec(HB,p)),SGS));BS=bnfsunit(B4,SF);HS=bnfsunit(HB,SH);print(["HS",HS[5],"FS",BS[5]]);

