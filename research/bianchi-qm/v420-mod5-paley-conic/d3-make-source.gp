rc(q)=lift(-polcoef(charpoly(q,'w),0));
{
K=nfinit(y^2-y+1);ww=Mod(y,y^2-y+1);
E=ellinit([1+ww,1,1,0,0],K);
N=idealnorm(K,ellglobalred(E)[1]);if(N!=73,error("source conductor"));
L=List();forprime(p=7,3000,if(p%3!=1 || p==73,next);
 pp=idealprimedec(K,p);
 for(i=1,#pp,pr=pp[i];listput(L,[p,rc(nfmodpr(K,ww,pr)),ellap(E,pr)%5])));
write("bianchi-mod5-paley-conic/d3-source.gp","Nr=",N,";");
write("bianchi-mod5-paley-conic/d3-source.gp","rowsrc=",Vec(L),";");
print("SOURCE input ",#L," signed residual Hecke traces");
}
