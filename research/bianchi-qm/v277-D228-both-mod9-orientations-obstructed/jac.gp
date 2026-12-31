read("reverse9.gp");
s=3*th/2;sp=subst(thpol,x,2*x/3)*81/16;emb(c)=subst(lift(c),z,aT);
pF=sum(i=0,4,emb(polcoef(sp,i))*x^i);G3=(emb(norm4(D9))/D9)*divrem(pF,x-s)[1];if(subst(pF,x,s),error("bad root"));bJ=16*poldisc(G3);bP=-27*bJ;if(!nfeltispower(TT,bP,2,&nu0),error("not -3sq"));nu=nfbasistoalg(TT,nu0);br=nfalgtobasis(TT,nu);print(["raw nu",br~,"support",idealfactor(TT,nu)]);R=Mod(y,TT.pol);
tbar(v)=Mod(subst(lift(v),y,-R),TT.pol);
my(rat=tbar(nu)/nu,w);print(["action on K,s:",tbar(aT)==-aT,tbar(s)==-s,"nu eigen",tbar(nu)==nu,tbar(nu)==-nu,"sigma(nu)/nu cube",nfeltispower(TT,rat,3,&w),"w",w]);print(["all automorphisms",nfgaloisconj(TT)]);print(["smaller nu lattice",idealred(TT,1/nu)]);

