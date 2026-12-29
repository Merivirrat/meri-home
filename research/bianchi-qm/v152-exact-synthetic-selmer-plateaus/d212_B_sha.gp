P=y^3+y^2+15*y-1;bn=bnfinit(P,1);nf=bn.nf;d=Mod(y,P);q=-53*d;
B=ellinit([0,5*q,0,8*q^2,0],nf);Bp=ellinit([0,-10*q,0,-7*q^2,0],nf);print("B torsion=",elltors(B)," B' torsion=",elltors(Bp));
for(p=5,11,if(!isprime(p),next);rr=polrootsmod(P,p);for(k=1,#rr,EE=ellinit(apply(v->subst(lift(v),y,rr[k]),B[1..5]));if(#EE==0,next);print("B p=",p," #=",ellcard(EE))));
