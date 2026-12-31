read("reverse-inverse.gp");
Drev=prod(j=1,#H,H[j]^if(lift(sol[j])==2,-1,lift(sol[j])));print(["small D",lift(Drev), "rel",cv4(Drev),"norm",norm4(Drev)]);
NR=norm4(Drev);if(!nfeltispower(K,NR,3,&rootN),error("norm cube"));rootN=nfbasistoalg(K,rootN);print(["cube norm root",rootN]);
ff=sum(i=0,4,subst(lift(polcoef(thpol,i)),z,aT)*x^i);gg0=divrem(ff,x-th)[1]/Drev;bf=16*poldisc(gg0);if(!nfeltispower(T,-27*bf,2,&rr),error("wrong discriminant"));aa3=nfbasistoalg(T,rr);print(["disc b factor",apply(v->[v[1].p,v[1].e,v[1].f,v[2]],Vec(idealfactor(T,bf)~)),"a3 norm",norm(aa3)]);EE1=ellinit([0,bf],T);EE2=ellinit([0,-27*bf],T);print(["cond",idealfactor(T,ellglobalred(EE2)[1])]);print(["tors",elltors(EE1)[1..2],elltors(EE2)[1..2]]);
