K=nfinit(y^2-y+15);w=Mod(y,y^2-y+15);
V=List();forprime(p=2,1000,for(i=1,#idealprimedec(K,p),pr=idealprimedec(K,p)[i];H=idealhnf(K,pr);listput(V,[idealnorm(K,pr),H[1,2],pr])));V=vecsort(Vec(V),[1,2]);V=V[1..100];
J=[[-80875,81375/2],[680,168],[848,-168],[960,896],[1536,224],[1760,-224],[1856,-896],[43975843136,11855370240],[55831213376,-11855370240],[-80375/2,-81375/2],[-42875/8,0]];
for(i=1,#J,j=J[i][1]+J[i][2]*w;E=ellinit([3*j*(1728-j)^3,2*j*(1728-j)^5],K);print("j-index ",i);T=vector(#V,r,pr=V[r][3];if(idealval(K,E.disc,pr)==0,ellap(E,pr),"bad"));print(T));
print("norm-labels ",vector(100,i,[V[i][1],V[i][2]]));
