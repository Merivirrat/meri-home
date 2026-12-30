E=ellinit([0,0,0,-4,4]);E2=ellinit([0,-59,0,-77,-121]);print("E88",ellglobalred(E)[1]," a3 ",ellap(E,3)," rank ",ellrank(E)," tors ",elltors(E));print("E44b",ellglobalred(E2)[1]," rank ",ellrank(E2)," tors ",elltors(E2));
for(i=1,3,N=[22,44,88][i];M=msinit(N,2,1);H=msnew(M);print("newdim N",N," ",matsize(H[1])));
M=msinit(88,2,1);H=msnew(M);C=H[1]*msfromhecke(M,[[3,x^2-x-4]],H);print("factor dims ",matsize(C));print("central symbols ",vector(matsize(C)[2],i,mseval(M,C[,i],[0,oo])));
f=-(x*x+2*x+3)*(x^4-4*x^3+16);forprime(p=3,13,if(p!=11,P=hyperellcharpoly(Mod(1,p)*f);print(p," P=",P," #=",subst(P,x,1))));
print("factor over Q ",factor(f));
