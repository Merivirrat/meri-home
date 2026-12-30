P=x^6+16*x^3+1036; bn=bnfinit(P,1); if(!bnfcertify(bn),error("cert")); nf=bn.nf; t=Mod(x,P); a=(t^3+26)/36; c=-26+36*a; om=a-1;
siggo(u)=Mod(subst(lift(u),x,lift(om*t)),P);
d=(3*t^5-65*t^4-370*t^3-1227*t^2-3958*t-8261)/27; d1=(151-1480*a)/3+(-252-260*a)*t/3+(-145+12*a)*t^2/3; if(d!=d1||d*siggo(d)*siggo(siggo(d))!=1,error("d"));
u=(-1-2*a)/7; C=c*u^3; j=-27*C/(2*(C-1)^2); D=C^2+52*C+1; yy=(-8*t^5-11*t^4+7*t^3+152*t^2-358*t-2968)/378; if(d*yy^2!=(u*t+2)^2-3||j!=44*a/3-1,error("inverse"));
print("disc=",nf.disc," Cl=",bn.clgp[1]," d=",nfalgtobasis(nf,d)," d norm=",d*siggo(d)*siggo(siggo(d)));print("C=",lift(C)," j=",lift(j)," D=",lift(D)); print("D sqrt ",nfeltissquare(nf,D,&rr)," ",lift(rr)); print("marked ",nfeltissquare(nf,1-4*j,&rr)," ",lift(rr)); print("marked ",nfeltissquare(nf,8*j-27,&rr)," ",lift(rr)); print("y=",nfalgtobasis(nf,yy));
