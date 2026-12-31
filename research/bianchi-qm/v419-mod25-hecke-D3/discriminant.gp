{
read("bianchi-mod25-hecke-D3/field-pre-data.gp");
if(!polisirreducible(newP) || poldegree(newP)!=24,error("field irreducibility"));
fac=[2,24;3,60;5,26;61,8;73,8];
if(prod(j=1,matsize(fac)[1],fac[j,1]^fac[j,2])!=abs(poldisc(newP)),error("poly discriminant"));
for(j=1,matsize(fac)[1],if(!isprime(fac[j,1]),error("bad factor")));
nf=nfinit(newP);if(nf.disc!=3^12*5^22*73^8 || nfdisc(newP)!=nf.disc || nf.sign!=[0,12],error("maximal order/discriminant"));
print("PASS irreducible degree24, polynomial disc factorization ",fac,", maximal-order discriminant ",factor(nf.disc));
}
