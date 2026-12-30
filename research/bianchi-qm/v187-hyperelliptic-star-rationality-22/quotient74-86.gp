verify(D)={
 my(f,pol,u,v,M,H,C,P);
 if(D==74,f=-2*x^5+47*x^4-328*x^3+946*x^2-4158*x-1369;pol=x^2-3*x-1;u=x^2+6*x+73;v=56*x+488,
 f=-16*x^5+245*x^4-756*x^3-1506*x^2-740*x-43;pol=x^2+x-5;u=x^2+30*x+17;v=-816*x-464);
 print("D",D," discriminant ",factor(poldisc(f))," u divides ",(f-v*v)%u==0," discr u ",poldisc(u)," norm ",polcoeff(u,0));
 M=msinit(D,2,1);H=msnew(M);C=H[1]*msfromhecke(M,[[3,pol]],H);
 print("new dimension ",matsize(H[1])," factor dimension ",matsize(C)," central evaluations ",vector(matsize(C)[2],i,mseval(M,C[,i],[0,oo])));
 forprime(p=3,7,P=hyperellcharpoly(Mod(1,p)*f);print("p",p," P ",P," # ",subst(P,x,1)));
};
verify(74);verify(86);
