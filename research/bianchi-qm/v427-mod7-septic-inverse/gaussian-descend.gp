{
read("bianchi-mod7-septic-inverse/gaussian-relative8.gp");
K=nfinit(y^4+16*y^2+36);ii=Mod(-(y^3+10*y)/12,K.pol);q=Mod((y^3+22*y)/12,K.pol);
F8=substvec(P8rel,[y,z],[ii,q]);
if(matsize(nffactor(K,F8))[1]!=1,error("relative octic irreducibility"));
R=rnfequation(K,F8,1);absP=R[1];w=R[2];ii=-(w^3+10*w)/12;q=(w^3+22*w)/12;
if(ii^2!=-1 || q^2!=-7,error("absolute embedding"));
nf=nfinit(absP);print("absolute degree ",poldegree(absP));
au=nfgaloisconj(nf);print("automorphism count ",#au);
tau=0;for(j=1,#au,u=Mod(au[j],absP);
 if(subst(lift(q),x,u)==-q && subst(lift(ii),x,u)==ii,tau=u)
);
if(tau==0 || subst(lift(tau),x,tau)!=Mod(x,absP),error("sign involution"));
Ki=nfinit(y^2+1);new=0;
for(k=1,8,
 a=Mod(x,absP)^k+tau^k;cp=charpoly(a,x);d=cp/gcd(cp,deriv(cp,x));d=d/pollead(d,x);
 if(poldegree(d)!=16,next);
 fac=nffactor(Ki,d);
 for(j=1,matsize(fac)[1],f=fac[j,1];if(poldegree(f)==8,
   if(substvec(lift(f),[x,y],[a,ii])==0,new=f;break)
 ));
 if(new!=0,break);
);
if(new==0,error("no degree8 relative trace generator"));
new=rnfpolredbest(Ki,new);print("source-only descended relative octic ",new);
write("bianchi-mod7-septic-inverse/gaussian-descended8.gp","P8new=",new,";");
print("PASS descent to Q(i) without original octic or full splitting field");
}
