{
read("bianchi-mod7-septic/reduced-septics.gp");
K=nfinit(base1);R=rnfequation(K,f1,1);P=R[1];q=R[2];r=Mod(x,P)-R[3]*q;
R2=polredbest(P,1);NP=R2[1];m=R2[2];qq=subst(lift(q),x,m);rr=subst(lift(r),x,m);
if(qq^2!=-7 || substvec(lift(f1),[x,y],[rr,qq])!=0,error("field structure"));
print("absolute polynomial=",NP);
if(rr!=Mod(x,NP),error("relative root not absolute generator"));
B=nfinit(NP);d=abs(poldisc(NP));fc=factor(d);
if(factorback(fc)!=d || sum(j=1,matsize(fc)[1],!isprime(fc[j,1]))>0,error("polynomial discriminant factorization"));
if(nfdisc(NP)!=B.disc || B.disc!=-11093087475772151355582592768 || B.sign!=[0,7],error("maximal field discriminant"));
print("polynomial disc factorization ",fc," maximal disc factorization ",factor(abs(B.disc)));
write("bianchi-klein-fano-selmer/qfield-data.gp","P=",NP,";\nq=",lift(qq),";\nr=",lift(rr),";");
print("PASS exact relative and absolute degree14 field, maximal discriminant");
}
