K=nfinit(y^2-y+15);w=Mod(y+1,y^2-y+15);
V=List();forprime(p=2,1000,for(i=1,#idealprimedec(K,p),pr=idealprimedec(K,p)[i];H=idealhnf(K,pr);listput(V,[idealnorm(K,pr),H[1,2],pr])));V=vecsort(Vec(V),[1,2]);V=V[1..100];
J=[[-11584,7168],[-2456,1785],[-2048,0],[640,192],[1216,-192],[1676,28],[1760,-28],[2899,-1785],[9920,-7168],[-243048653/16,327638535/16],[2352637/4096,0],[92483369/2,-327638535/16]];
for(i=1,#J,j=J[i][1]+J[i][2]*w;E=ellinit([3*j*(1728-j)^3,2*j*(1728-j)^5],K);print("j-index ",i);T=vector(#V,r,pr=V[r][3];if(idealval(K,E.disc,pr)==0,ellap(E,pr),"bad"));print(T));
print("norm-labels ",vector(100,i,[V[i][1],V[i][2]]));
