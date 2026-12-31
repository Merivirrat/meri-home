{
read("bianchi-mod25-hecke-D3/field-pre-data.gp");
ii=Mod(iz,newP);
read("bianchi-mod25-hecke-D3/family.gp");
read("bianchi-mod25-hecke-D3/recovered.gp");
nf=nfinit(newP);print("factor cusp start");
cf=nffactor(nf,CuspD);deg=vecsort(vector(matsize(cf)[1],i,poldegree(cf[i,1])));
print("cusp factor degrees ",deg);
if(deg!=[2,5,5],error("bad factors"));
Q5=select(q->poldegree(q)==5,Vec(cf[,1]));
ratio=Mod(subst(Q5[1],x,ii/4)/subst(Q5[2],x,ii/4),newP);
R1=nfroots(nf,x^5-ratio/drec);R2=nfroots(nf,x^5-ratio*drec);
a=#R1>0;b=#R2>0;
if(a+b!=1,error("cusp ratio mismatch"));
if(a,if(Mod(R1[1],newP)^5!=ratio/drec,error("false fifth root")),if(Mod(R2[1],newP)^5!=ratio*drec,error("false fifth root")));
print("ratio D or inverse? ",a," ",b," exact root verified");
print("POSTHOC D3 CUSP CONTROL PASS");
}
