f=-2*(x^2+1)*(x^2+2*x+5)*(x^2-2*x+5);
E1=ellinit([0,-14,0,124,-200]);E2=ellinit([0,-62,0,700,-5000]);print("E1 ",ellrank(E1)," ",elltors(E1)," E2 ",ellrank(E2)," ",elltors(E2));
forprime(p=3,11,if(p==5,next);print(p," ",subst(hyperellcharpoly(f*Mod(1,p)),x,1)));
U=[x^2+1,x^2+2*x+5,x^2-2*x+5,x^2+3,x^2+3,x^2+11,x^2+11,x^2-4*x/3+5/3,x^2-4*x/3+5/3,x^2+4*x/3+5/3,x^2+4*x/3+5/3];
V=[0,0,0,8,-8,40,-40,(80-40*x)/9,-(80-40*x)/9,(80+40*x)/9,-(80+40*x)/9];
for(i=1,#U,u=U[i];v=V[i];if(lift(Mod(v*v-f,u)),error("point"));print(u," ",v," t=",lift(Mod((x*x+3)^3,u)/Mod((x*x-1)^2,u))));
P=(x-1)^2*(x^2-6*x+1)-9*x^3;print("exception polynomial ",P," galois ",polgalois(P)," disc ",factor(poldisc(P)));print("factor over K ",nffactor(nfinit(y*y+11),P));
