read("desc.gp");
F=TT;nu=Mod(subst(lift(desc),z,w),TT.pol);E=ellinit([0,-nu^2/27],F);Ep=ellinit([0,nu^2],F);Sf=concat(Vec(idealprimedec(F,2)),Vec(idealprimedec(F,3)));G=concat(F.fu,bnfsunit(F,Sf)[1]);if(#G!=7||F.no%3==0||F.tu[1]%3==0,error("global S-class"));print(["Selmer ambient",#G,"nu",nu]);
Sdata=vector(#Sf,i,my(P=Sf[i],l=elllocalred(E,P),k=elllocalred(Ep,P),r=k[4]/l[4]*idealnorm(F,P)^idealval(F,k[3][1]/l[3][1],P),n=valuation(r,3),mu=nfislocalpower(F,P,-3,2));if(r!=3^n,error("bad ratio"));print(["local ratio",P.p,P.e,P.f,r,mu,"dim",mu+n,"vNu",idealval(F,nu,P)]);[n,mu+n]);TAM=vecsum(apply(q->q[1],Sdata))-F.sign[2]-1;print(["global phi/dual",TAM]);

