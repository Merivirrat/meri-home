default(parisize,500000000);R0=polredbest(y^6-858*y^3+59049,1);L=bnfinit(R0[1],1);r=R0[2]/9;A=r^3;B=286/243-A;if(A*B!=1/9,error("roots"));
d=-3*(1+r+1/r);c4=-27*d^2;c6=286/3*d^3;E=ellinit([0,0,0,c4,c6],L);t=3*x;g=t^3-243*t+2574;P0=rnfpolredbest(L,g,3);Q0=subst(P0[1],x,z);b=Mod(subst(lift(P0[2]),x,z),Q0);e0=Mod(subst(lift(P0[3]),x,z),Q0);emb(v)=subst(lift(v),y,b);
M=bnfinit(Q0,1);e=emb(d)*e0;if(e^3+emb(c4)*e+emb(c6),error("cubic map"));print("fields ",L.pol," ",M.pol);print("provisional class ",L.cyc," ",M.cyc);
SS=[2,3,7,31];S=concat(apply(p->Vec(idealprimedec(L,p)),SS));T=concat(apply(p->Vec(idealprimedec(M,p)),SS));US=bnfsunit(M,T);if(US[5][1]%2==0,error("2Sclass"));V=concat([M.tu[2]],concat(M.fu,US[1]));print("S places/dims ",#S," ",#T," ",#V," Sclass ",US[5][1]);
