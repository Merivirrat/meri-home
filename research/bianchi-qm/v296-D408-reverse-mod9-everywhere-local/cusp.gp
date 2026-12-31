K=bnfinit(z^2+102,1);a=Mod(z,z^2+102);A0=63730582062*a-1035776830575;B0=15855984354029202*a-319098888097107752;E0=ellinit([A0,B0],K);print(["E0",E0[4],E0[5],"support",apply(v->[v[1].p,v[1].f,v[2]],Vec(idealfactor(K,ellglobalred(E0)[1])~))]);
cp=x^4+2*A0/9*x^2+4*B0/27*x-A0^2/243;
co=polcompositum(x^4+30*x^2-1088*x+3489,x^2+102,1)[1];T=bnfinit(subst(co[1],x,y),1);aT=Mod(subst(lift(co[3]),x,y),T.pol);t0=Mod(subst(lift(co[2]),x,y),T.pol);print(["certclass",T.cyc,bnfcertify(T),T.sign]);
pp=sum(i=0,4,subst(lift(polcoef(cp,i)),z,aT)*x^i);
Rs=nfroots(T,pp);print(["cusp roots",#Rs]);if(#Rs!=1,error("cusp line isom"));th=Rs[1];if(subst(pp,x,th),error("not root"));print(["cusp generator",lift(th)]);
