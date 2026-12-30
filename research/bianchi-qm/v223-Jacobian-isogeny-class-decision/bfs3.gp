default(parisizemax,4000000000);
short(E)=[-E.c4/48,-E.c6/864];
bfs3(E,K)={my(Q=List([short(E)]),J=List([E.j]),i=1,A,B,f,R,r,E1,co,fac,F,P,subs);while(i<=#Q,co=Q[i];A=co[1];B=co[2];f=x^4+2*A*x^2+4*B*x-A^2/3;fac=nffactor(K,f)[,1];if(vecsort(Vec(apply(poldegree,fac)))!=[1,3],error("factor type"));F=select(g->poldegree(g)==3,fac)[1];P=polredabs(rnfequation(K,F));subs=nfsubfields(P,3);if(#subs,error("has cubic subfield"));print("line field ",i," ",P," subfields ",subs);R=nfroots(K,f);if(#R!=1,error("rational lines"));for(j=1,#R,r=R[j];E1=ellinit([-9*A-30*r^2,-27*B-42*A*r-70*r^3],K);if(!setsearch(Set(Vec(J)),E1.j),listput(Q,short(E1));listput(J,E1.j)));i++);if(#Q!=2,error("BFS3 size"));print("vertices ",apply(liftall,Vec(Q)));#Q};
K=bnfinit(y^2-y+8);a=Mod(y,K.pol);E=ellinit([0,0,0,81648*a-2083104,-70462224*a+1134930960],K);print([31,"5050.10-c",bfs3(E,K)]);
K=bnfinit(y^2-y+8);a=Mod(y,K.pol);E=ellinit([0,0,0,-3645*a+3861,48114*a+457758],K);print([31,"5058.1-a",bfs3(E,K)]);
K=bnfinit(y^2-y+15);a=Mod(y,K.pol);E=ellinit([0,0,0,-825*a+4650,10160*a+119686],K);print([59,"1044.1-a",bfs3(E,K)]);
print("PASS");
