\\ Extract explicit Mordell-Weil point on elliptic resolvent twist from known genus3 point.
read("selmer.gp");
vroot=(12+7*w)/43; if(vroot^2!=j,error("square root j"));
ms=nfroots(nf,x^2+3*z^2+16*j); if(#ms!=2,error("no pair difference product"));
E1=ellinit([0,-z,0,z^2,0],nf); E=ellinit([0,2*eps,0,-3*eps^2,0],nf);
do_point(k)={my(m=ms[k],U,V,X,Y,X2,Y2,Q);
 U=4*j/(z+m); V=-4*z*vroot/(z+m); if(V^2!=-(U^4+z*U^2+z^2),error("quotient quartic"));
 X=-U^2;Y=-U*V;if(!ellisoncurve(E1,[X,Y]),error("E1 point"));
 X2=X-z+z^2/X;Y2=Y*(1-z^2/X^2);Q=[X2/gen^2,Y2/gen^3];if(!ellisoncurve(E,Q),error("E0 twist point"));
 print("point ",k,": X=",nfalgtobasis(nf,Q[1])," Y=",nfalgtobasis(nf,Q[2])," torsion order=",ellorder(E,Q));return(Q);
};
Q1=do_point(1);Q2=do_point(2);
forprime(p=5,53,LL=idealprimedec(nf,p); for(i=1,#LL,pr=LL[i];if(pr.f<=2,print("good reduction ",p," f=",pr.f," #=",ellcard(E,pr)))));
