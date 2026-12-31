P=y^6-2*y^5+y^4+7*y^3+24*y^2+31*y+20;T=nfinit(P);r=Mod(y,P);aa=4/25*r^5-2/5*r^4+9/25*r^3+11/25*r^2+103/25*r+17/5;d=37+7*aa;L=12421523626-1252207026*aa;B=-50698145340-4747345380*aa;C=L*(x^2-d)^2*(x^2+d)+B*x*(x^4+14/9*d*x^2+d^2);F=nffactor(T,C)[,1];if(Vec(apply(poldegree,F))!=[2,4],error("wrong blocks"));G=F[1];u=-polcoef(G,1)/2;D=u^2-polcoef(G,0);
basis=[1,aa,r,r*aa,r^2,r^2*aa];MM=matrix(6,6,i,j,polcoef(lift(basis[j]),i-1,y));a=Mod(z,z^2-z+8);K=nfinit(z^2-z+8);rf=y^3-y^2+(2*a-1)*y+a+3;
rel(v)={my(col=matsolve(MM,vector(6,j,polcoef(lift(v),j-1,y))~));Mod(sum(i=1,3,(col[2*i-1]+a*col[2*i])*y^(i-1)),rf)};
U=rel(u);DD=rel(D);nd=norm(DD);if(!nfeltispower(K,nd,2,&s),error("norm not square"));s=nfbasistoalg(K,s);m=s/DD;if(norm(m)/m!=DD,error("bad parametrization"));d=37+7*a;ll=12421523626-1252207026*a;bl=-50698145340-4747345380*a;C0=ll*(x^2-d)^2*(x^2+d)+bl*x*(x^4+14/9*d*x^2+d^2);
if(polresultant(rf,(x-lift(U))^2-lift(DD),y)!=C0/ll,error("model does not match"));
print(["u, power basis r over K",lift(U)]);print(["D, power basis",lift(DD)]);print(["s=sqrt Norm D",s]);print(["m=s/D, power basis",lift(m)]);print("PASS C0/lc=Norm_T/K((x-u)^2-N(m)/m)");
