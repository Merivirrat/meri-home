p=13;c=124/27;E=ellinit([0,-27,0,-18*c,-3*c^2]);h=Mod(y,y^3-3+O(p^40));G=eval(readstr("gen.txt")[1]);N=ellcard(ellinit([0,-27,0,-18*c,-3*c^2],ffgen(Mod(1,p)*(x^3-3),'x)));V=matrix(3,2);
for(j=1,2,P=apply(k->subst(lift(k),y,h),G[j]);R=ellmul(E,P,N);t=-R[1]/R[2];for(i=1,3,V[i,j]=Mod(lift(polcoef(lift(t),i-1,y)/p),p)));
print([p,N,V,matrank(V)]);if(matrank(V)!=2||V[1,1]||V[1,2],error("rank or trace"));print("PASS log span is tracezero at 13");
