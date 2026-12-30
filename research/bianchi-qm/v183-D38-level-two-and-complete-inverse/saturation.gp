F=y^3-y^2+15*y-35;nf=nfinit(F);T=Mod(y,F);xx=T^2+T+17;P=[xx,-4*xx];
E0=[0,-7,0,-5,-1]; E=ellinit(E0,nf);
if(!ellisoncurve(E,P),error("point"));
print("F disc ",nf.disc," field ",polredabs(polcompositum(F,y*y+2315)[1])," minpoly x ",minpoly(xx)," order ",ellorder(E,P));
for(i=1,5,p=[5,7,29,59,307][i];print("p ",p," cardinal ",ellcard(ellinit(E0,p)));prs=idealprimedec(nf,p);for(k=1,#prs,if(prs[k].f!=1,next);mp=nfmodprinit(nf,prs[k]);rp=vector(2,h,nfmodpr(nf,P[h],mp));print("x residue ",rp[1]," order ",ellorder(ellinit(E0,ffgen(rp[1])),rp))));
