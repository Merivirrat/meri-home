{
read("bianchi-mod25-hecke-Qi/field-pre-data.gp");
if(!polisirreducible(newP) || poldegree(newP)!=24,error("field irreducibility"));
fac=[2,318;3,52;5,26;7,12;41,8;43,8];
if(prod(j=1,matsize(fac)[1],fac[j,1]^fac[j,2])!=abs(poldisc(newP)),error("poly discriminant"));
for(j=1,matsize(fac)[1],if(!isprime(fac[j,1]),error("bad factor")));
nf=nfinit(newP);if(nf.disc!=2^56*5^18*41^8 || nfdisc(newP)!=nf.disc || nf.sign!=[0,12],error("maximal order/discriminant"));
print("PASS irreducible degree24, polynomial disc factorization ",fac,", maximal-order discriminant ",factor(nf.disc));
}
