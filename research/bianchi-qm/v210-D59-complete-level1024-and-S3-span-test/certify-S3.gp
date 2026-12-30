K=bnfinit(y^2-y+15,1);if(!bnfcertify(K),error("class uncertified"));a=Mod(y,y^2-y+15);
V=List();forprime(p=2,1000,Q=idealprimedec(K,p);for(i=1,#Q,pr=Q[i];H=idealhnf(K,pr);listput(V,[idealnorm(K,pr),H[1,2],pr])));V=vecsort(Vec(V),[1,2]);V=V[1..100];
print("norm and HNF upper-right ",vector(100,i,[V[i][1],V[i][2]]));
for(c=0,1,aa=if(c,1-a,a);for(k=0,1,A=-297*aa-270;B=(-1)^k*(-1728*aa+17118);E=ellinit([A,B],K);if(ellglobalred(E)[1]!=[32,0;0,32],error("conductor"));if(ellap(E,idealprimedec(K,2)[1])!=0 || elllocalred(E,idealprimedec(K,2)[1])[1]!=5,error("local bad"));label=if(c,if(k,"b","k"),if(k,"c","l"));print(label," ",A," ",B," j ",E.j," cond ",ellglobalred(E)[1]);T=vector(#V,r,pr=V[r][3];if(pr.p==2,0,ellap(E,pr)));print(T)));
