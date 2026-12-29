read("extract.gp");
z=varhigher("z",x);
P=z^4+67*z^3-111*z^2+67*z+1;
g=polgalois(P);
if(!polisirreducible(P)||g[1]!=8,error("wrong quartic"));
print("quartic group ",g," disc ",factor(poldisc(P)));
T=nfroots(bm,P);if(#T!=4,error("not split M"));
print("all quartic roots in M ",#T);
W=anti*K3*sol2[3];
print("plane3 ",lift(W));
Q=matrix(#GM,#T,i,j,0);
{for(j=1,#T,
 Q[,j]=lift(Mod(coords(T[j]),3));
 if(matrank(concat(W,Mod(Q[,j],3)))!=2,error("wrong class"));
 print("root ",j," cubic coordinates ",Vec(Q[,j]))
)}
if(matrank(Mod(Q,3))!=2,error("not spanning"));
print("quartic roots span exact plane3; full splitting degree ",poldegree(bm.pol)*3^matrank(Mod(Q,3)));
