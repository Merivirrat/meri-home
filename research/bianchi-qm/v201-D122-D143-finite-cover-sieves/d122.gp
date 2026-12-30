p=3;PP=List();for(i=0,3^5-1,f=Mod(1,p)*x^5+Pol(digits(i,3))*Mod(1,p);if(polisirreducible(f),for(c=1,2,g=c*f;if(hyperellcharpoly(g)==x^4-x^3+3*x^2-3*x+9,listput(PP,g)))));PP=Vec(PP);print(#PP);
B=List();for(i=0,3^2-1,f=Mod(1,p)*x^2+Pol(digits(i,3))*Mod(1,p);if(polisirreducible(f),for(c=1,2,g=c*x*f;if(hyperellcharpoly(g)==x^2+2*x+3,listput(B,g)))));B=Vec(B);print(#B);
T2=x^6+x^5+4*x^4+8*x^3+12*x^2+9*x+27;W=List();for(i=1,#PP,for(j=1,#B,f=PP[i]*B[j];if(hyperellcharpoly(f)==T2,listput(W,[Vecrev(lift(PP[i])),Vecrev(lift(B[j])),Vecrev(lift(f))]))));print(#W);print(Vec(W));
