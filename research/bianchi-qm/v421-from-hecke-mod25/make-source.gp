rc(q)=lift(-polcoef(charpoly(q,'w),0));
{
K=nfinit(y^2-y+1);ww=Mod(y,y^2-y+1);ii=ww;
read("bianchi-mod25-hecke-D3/family.gp");
E=ellinit([0,0,0,A1,B1],K);
N=idealnorm(K,ellglobalred(E)[1]);if(N!=145543303171453,error("bad target conductor"));
L=List();forprime(p=7,3000,if(p%3!=1 || N%p==0,next);
 pp=idealprimedec(K,p);
 for(i=1,#pp,pr=pp[i];listput(L,[p,rc(nfmodpr(K,ww,pr)),ellap(E,pr)%5])));
write("bianchi-from-hecke-mod25/source-signed.gp","Nr=",N,";");
write("bianchi-from-hecke-mod25/source-signed.gp","rowsrc=",Vec(L),";");
print("SOURCE target E1 input ",#L," signed residual Hecke traces (no equation)");
}
