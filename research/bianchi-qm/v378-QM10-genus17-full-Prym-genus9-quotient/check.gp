rr=emb(r);kk=-e0/3;hh=(3*rr^3+kk)/(rr*(kk^2-1));sq217=(243*rr^3-143)/8;if(hh^3!=3||kk^3-3*kk!=286/81||sq217^2!=217,error("relative tower"));
if(HB.sign[1]+HB.sign[2]+#T!=#V,error("global S-unit dimension"));
{for(i=1,#V, my(mm=nfeltnorm(M,V[i]),den=denominator(nfalgtobasis(M,V[i])),ns=Set(Vec(factor(abs(numerator(mm)*den*denominator(mm)))[,1])));if(#setminus(ns,SS),error("not an S-unit: ",i," ",ns)));}
if(US[5][1]!=1||L.sign[1]!=2||matsize(CS)[2]!=4,error("bounds"));
v0=4;a=-243*(1+r+r^2);xxx0=a*(A-B)/(1-r)+a*r^2;yyy0=a*(A-B)*v0/(1-r)^2;P=[xxx0/9,yyy0/27];if(!ellisoncurve(E,P),error("P0 image"));print("tower, S-unit support, Selmer bound, basepoint PASS");
