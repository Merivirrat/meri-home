f=-(4*x*x+6*x+9)*(3*x^3-7*x*x-3*x-1)*(3*x^3+x*x-3*x-9);print("disc ",factor(poldisc(f)));forprime(p=5,29,if(93%p,P=hyperellcharpoly(Mod(1,p)*f);print(p," ",P," #",subst(P,x,1))));
M=msinit(93,2,1);H=msnew(M);C=H[1]*msfromhecke(M,[[5,x^3+2*x*x-5*x-2]],H);print("dims ",matsize(H[1])," factor ",matsize(C)," central ",vector(matsize(C)[2],i,mseval(M,C[,i],[0,oo])));
