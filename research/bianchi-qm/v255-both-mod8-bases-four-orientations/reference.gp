read("hecke-s4.gp");
read("first-reference.gp");t0=(FIRST[1]+FIRST[2]*A)/FIRST[3];th=Mod(y,RF);c0=1-2*t0;d0=poldisc(RF);fp=3*th^2-2*th+2*A-1;AP=-Dstar*d0/fp;myis(v)=sum(k=0,2,subst(lift(polcoef(lift(v),k,y)),z,aT)*r^k);
fc0=subst(RF,y,c0);B0=-(fp/d0)*fc0/(c0-th);if(!nfeltispower(T,myis(B0/Dstar),2,&cert),error("not genuine mod4 point"));print(["independently recovered first t",t0,"source square",nfbasistoalg(T,cert),"f(c)",fc0,"rational ramification candidates",factor(2*5*31*101*numerator(norm(fc0))*denominator(norm(fc0)))]);
H=polresultant(RF,x-(y-t0)^2,y);E0=ellinit([0,polcoef(H,2),0,polcoef(H,1),polcoef(H,0)],K);print(["reference",H,"discriminant ideal factors",idealfactor(K,E0.disc)]);
