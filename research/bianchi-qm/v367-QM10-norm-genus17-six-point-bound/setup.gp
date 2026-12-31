default(parisize,500000000);F=bnfinit(y^3-3,1);r=Mod(y,F.pol);g=x^3-3*x^2-26376*x-1625008;PK=rnfpolredbest(F,g,3);Q0=subst(PK[1],x,z);rr0=Mod(subst(lift(PK[2]),x,z),Q0);xi=Mod(subst(lift(PK[3]),x,z),Q0);H=bnfinit(Q0,1);
xi0=(xi+80)/9;k=2+(124/27)/xi0;S=concat(apply(p->Vec(idealprimedec(H,p)),[2,3,7,31]));HS=bnfsunit(H,S);if(!bnfcertify(H)||HS[5][1]%2==0,error("Sclass"));V=concat([H.tu[2]],concat(H.fu,HS[1]));n=#V;
h=rr0;a0=-27*(h^2-k*h+1);aa=2*a0*(7-k^2);bb=a0^2*(k^2-1)^2;bp=aa^2-4*bb;if(bp!=48*a0^2*(4-k^2)||subst(g,x,xi)||h^3!=3,error("constants"));
sup(t)=Set(apply(v->v.p,Vec(idealfactor(H,t)[,1])));

if(setminus(sup(bb),[2,3,7,31])!=[]||setminus(sup(bp),[2,3,7,31])!=[],error("support"));if(H.sign[1]!=1,error("real"));
print("H ", H.pol," class groups ",H.cyc," S-class ",HS[5][1]," S-unit dimension ",n," support b,b' ",sup(bb)," ",sup(bp));
