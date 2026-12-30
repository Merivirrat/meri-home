L=[[21,-7*x^4+94*x^2-343],[33,-3*x^4-10*x^2-243],[34,-3*x^4+26*x^3-53*x^2-26*x-3],[46,-x^4+45*x^2-512]];
for(i=1,#L,D=L[i][1];f=L[i][2];a=polcoef(f,4);b=polcoef(f,3);c=polcoef(f,2);d=polcoef(f,1);e=polcoef(f,0);i0=12*a*e-3*b*d+c*c;j0=72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c^3;E=ellminimalmodel(ellinit([0,0,0,-27*i0,-27*j0]));print([D,i0,j0,E[1..5],ellrank(E),elltors(E)]));
