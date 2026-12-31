rc(q)=lift(-polcoef(charpoly(q,'w),0));
{
Knf=nfinit(y^2-y+1);ii=Mod(y,y^2-y+1);
read("bianchi-mod25-hecke-D3/family.gp");
E0=ellinit([1+ii,1,1,0,0],Knf);
if(-E0.c4/48!=17/48-3*ii/16 || -E0.c6/864!=109/864-ii/8,error("short model mismatch"));
ET=ellinit([0,0,0,A1,B1],Knf);
N0=ellglobalred(E0)[1];Nt=ellglobalred(ET)[1];
print("E0 cond ",N0," Norm ",idealnorm(Knf,N0));
print("E1 cond ",Nt," Norm ",idealnorm(Knf,Nt)," bad rational factors ",factor(idealnorm(Knf,Nt)));
for(i=1,2,pr=idealprimedec(Knf,7)[i];print("p7 w=",rc(nfmodpr(Knf,ii,pr))," traces E0/E1 ",ellap(E0,pr)," ",ellap(ET,pr)));
for(j=1,2,p=if(j==1,19,61);for(i=1,2,pr=idealprimedec(Knf,p)[i];print("p",p," i=",rc(nfmodpr(Knf,ii,pr))," trace E0 ",ellap(E0,pr))));
V=List();
forprime(p=7,30000,
 if(p%3!=1 || p%5!=1 || idealnorm(Knf,Nt)%p==0 || idealnorm(Knf,N0)%p==0,next);
 qqs=idealprimedec(Knf,p);
 for(i=1,#qqs,pr=qqs[i];listput(V,[p,rc(nfmodpr(Knf,ii,pr)),ellap(ET,pr)]))
);
write("bianchi-mod25-hecke-D3/trace-data.gp","target_cond=",Nt,";");
write("bianchi-mod25-hecke-D3/trace-data.gp","target_cond_norm=",idealnorm(Knf,Nt),";");
write("bianchi-mod25-hecke-D3/trace-data.gp","TA=",Vec(V),";");
print("Generated ",#V," genuine target Hecke rows over K, p split and p=1 mod5");
}
