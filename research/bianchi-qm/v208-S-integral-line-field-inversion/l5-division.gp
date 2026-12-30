default(parisizemax,8000000000);
i=Mod(z,z^2+1);j=(-13-6*i)^3;A=3*j*(1728-j)^3;B=2*j*(1728-j)^5;E=ellinit([A,B]);P5=elldivpol(E,5)/5;
if(!polisirreducible(P5),error("division polynomial reducible"));
x0=Mod(x,P5);f=x0^3+A*x0+B;ps=3*x0^4+6*A*x0^2+12*B*x0-A^2;w=2*x0-ps/(4*f);
Pw=minpoly(5*w,y);Pw=Pw/pollead(Pw);if(poldegree(Pw)!=6,error("not degree6"));
Pn=liftall(subst(liftall(Pw),z,Mod(-z,z^2+1))*Pw);Pn=subst(Pn,z,0);if(poldegree(Pn)!=12||!polisirreducible(Pn),error("not degree12"));Q=polredabs(Pn);print("absolute field ",Q);
P=x^12-20*x^9-26*x^7+110*x^6+260*x^4-100*x^3+205*x^2-130*x+25;if(subst(Q,y,x)!=P,error("incorrect field"));print("PASS");
