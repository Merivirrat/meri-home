{
read("bianchi-mod25-hecke-recovery/family.gp");
read("bianchi-mod25-hecke-recovery/recovered.gp");
nf=nfinit(Fpol); cusp=nffactor(nf,D);
deg=vecsort(vector(matsize(cusp)[1],i,poldegree(cusp[i,1])));
if(deg!=[2,5,5],error("unexpected cusp factor degrees"));
print("Independent cusp factor degrees ",deg);
Q5=select(q->poldegree(q)==5,Vec(cusp[,1]));
ratio=Mod(subst(Q5[1],x,0)/subst(Q5[2],x,0),Fpol);
R1=nfroots(nf,x^5-ratio/drec); R2=nfroots(nf,x^5-ratio*drec);
a=#R1>0;b=#R2>0;
if(a+b!=1,error("cusp ratio mismatch or unexpectedly trivial"));
if(a,if(Mod(R1[1],Fpol)^5!=ratio/drec,error("false fifth root")),
     if(Mod(R2[1],Fpol)^5!=ratio*drec,error("false fifth root")));
print("Independent normalized cusp ratio D or inverse? ",a," ",b,"; exact fifth root witness verified");
print("POSTHOC CUSP VALIDATION PASS");
}
