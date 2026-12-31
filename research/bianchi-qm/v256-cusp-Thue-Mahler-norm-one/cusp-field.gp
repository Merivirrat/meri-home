read("cusp.gp");K=nfinit(z^2-z+8);b=-(103*a+133)/16;c=(-20517+7293*a)/256;d=-(922807-365103*a)/4096;
fc=y^3+b*y^2+c*y+d;sh=y^3+A*y+B;
f0=polresultant(z^2-z+8,liftall(Z),z);pr=polredbest(f0,1);pa=pr[1];H=nfinit(pa);k0=pr[2]*3;T=nfinit(y^6-2*y^5+y^4+7*y^3+24*y^2+31*y+20);if(poldegree(pa)!=12,error("wrong cusp field"));
sp=[2,5,101];ct(nf,s)=vector(#s,i,#idealprimedec(nf,s[i]));
HC=ct(H,sp);TC=ct(T,sp);print(["cusp defining polynomial",pa,"discriminant absolute",factor(abs(H.disc)),"r1r2",H.sign,"H S-prime counts",HC,"T counts",TC,"S unit dimensions [H,T,norm-one]",H.sign[2]-1+vecsum(HC),T.sign[2]-1+vecsum(TC),H.sign[2]-T.sign[2]+vecsum(HC)-vecsum(TC)]);
