{
read("bianchi-mod5-paley-conic/d3-field-input.gp");
read("bianchi-from-hecke-mod25/reference-data.gp");
nf=nfinit(newP);K=nfinit(y^2-y+1);wf=Mod(iz,newP);
E0=ellinit(ER2,K);
f=elldivpol(E0,5);fF=Polrev(vector(13,j,subst(lift(polcoef(f,j-1)),y,wf)),x);
cf=nffactor(nf,fF);deg=vecsort(vector(matsize(cf)[1],i,poldegree(cf[i,1])));
if(deg!=[1,1,10],error("unexpected division-field pattern"));
f1=select(q->poldegree(q)==1,Vec(cf[,1]));xx=lift(-polcoef(f1[1],0));
if(subst(fF,x,Mod(xx,newP))!=0,error("bad 5torsion root"));
write("bianchi-from-hecke-mod25/field-E2-data.gp","newP=",newP,";");
write("bianchi-from-hecke-mod25/field-E2-data.gp","iz=",iz,";");
write("bianchi-from-hecke-mod25/field-E2-data.gp","thx=",xx,";");
print("PASS source-only reference x-field derived from actual new model [1,1,10]");
}
