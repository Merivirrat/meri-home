P=y^2+1;nf=nfinit(P);ii=Mod(y,P);
gens=[ii,1+ii,2+ii,2-ii,4+ii,4-ii];gs=vector(64,k,prod(i=1,6,if(bittest(k-1,i-1),gens[i],1)));
e2=102-34*ii;e3=170-510*ii;E=ellinit([0,-e2-e3,0,e2*e3,0],nf);Q=[230+70*ii,-1640-4520*ii];if(!ellisoncurve(E,Q),error("Q"));
mask(x0)={for(k=1,#gs,if(#nfroots(nf,x^2-x0/gs[k]),return(k-1)));error("mask")};
T1=[mask(e2*e3),mask(-e2)];T2=[mask(e2),mask(e2*(e2-e3))];QQ=[mask(Q[1]),mask(Q[1]-e2)];
Tor=[T1,T2,[bitxor(T1[1],T2[1]),bitxor(T1[2],T2[2])],[0,0]];
print("torsion classes=",Tor," Q=",QQ," Q nondivisible mod tors=",!setsearch(Set(Tor),QQ));
