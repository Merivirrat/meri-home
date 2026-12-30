default(parisizemax,8000000000);
i=Mod(z,z^2+1);j=(-13-6*i)^3;A=3*j*(1728-j)^3;B=2*j*(1728-j)^5;E=ellinit([A,B]);P7=elldivpol(E,7)/7;
if(!polisirreducible(P7),error("division polynomial reducible"));
x0=Mod(x,P7);f=x0^3+A*x0+B;ps=3*x0^4+6*A*x0^2+12*B*x0-A^2;
G=x0^6+5*A*x0^4+20*B*x0^3-5*A^2*x0^2-4*A*B*x0-8*B^2-A^3;w=3*x0-ps/(4*f)-8*f*G/ps^2;
Pw=minpoly(7*w,y);Pw=Pw/pollead(Pw);if(poldegree(Pw)!=8,error("not degree8"));Pn=liftall(subst(liftall(Pw),z,Mod(-z,z^2+1))*Pw);Pn=subst(Pn,z,0);if(poldegree(Pn)!=16||!polisirreducible(Pn),error("not degree16"));Q=polredabs(Pn);print("absolute field ",Q);P=x^16-8*x^15-12*x^14+112*x^13+826*x^12-2520*x^11-11088*x^10+8282*x^9+127091*x^8+39244*x^7-615776*x^6-248850*x^5-933534*x^4+895860*x^3+16132465*x^2-61107038*x+140191945;if(subst(Q,y,x)!=P,error("incorrect field"));print("PASS");
