{
read("bianchi-mod7-septic-inverse/relative8.gp");
K=nfinit(y^2+7);F8=subst(P8rel,y,Mod(y,K.pol));
if(matsize(nffactor(K,F8))[1]!=1,error("relative octic irreducible"));
R=rnfequation(K,F8,1);absP=R[1];q=R[2];nf=nfinit(absP);
print("absolute degree ",poldegree(absP));
au=nfgaloisconj(nf);print("automorphisms count ",#au);
tau=0;for(j=1,#au,u=Mod(au[j],absP);if(subst(lift(q),x,u)==-q,tau=u));
if(tau==0,error("no sign involution"));
if(subst(lift(tau),x,tau)!=Mod(x,absP),error("not involution"));
new=0;
for(k=1,8,
 a=Mod(x,absP)^k+tau^k;cp=charpoly(a,x);
 d=cp/gcd(cp,deriv(cp,x));d=d/pollead(d,x);
 if(poldegree(d)==8 && cp==d^2 && polisirreducible(d),new=d;break);
);
if(new==0,error("no degree8 trace generator"));
new=polredbest(new);print("source-only descended octic ",new);
write("bianchi-mod7-septic-inverse/descended8.gp","P8new=",new,";");
print("PASS descent to Q without using original octic or full splitting field");
}
