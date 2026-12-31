z=varhigher("z",y);F=nfinit(y^3-3);h=Mod(y,F.pol);c=124/27;E=ellinit([0,-27,0,-18*c,-3*c^2]);
Z=[9*z^2-3*z+1,19*z^2+6*z+7];Y=[64*z/3-32/9,(1915*z-1607)/361];
point(T,Y)=[c*h*T/(h*T-1)^2,c*Y/(3*(h*T-1)^3)];
G=vector(2);
for(i=1,2,T=Mod(z,Z[i]);v=point(T,subst(Y[i],z,T));w=point(-polcoef(Z[i],1,z)/polcoef(Z[i],2,z)-T,subst(Y[i],z,-polcoef(Z[i],1,z)/polcoef(Z[i],2,z)-T));G[i]=apply(k->polcoef(lift(k),0,z),elladd(E,v,w));if(!ellisoncurve(E,G[i]),error("not on E",G[i]));print(G[i]));
print("E points z1: ",point(1,4));
write("gen.txt",G);
