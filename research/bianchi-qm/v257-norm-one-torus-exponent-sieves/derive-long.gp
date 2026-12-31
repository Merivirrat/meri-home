read("cusp.gp");b=-(103*a+133)/16;
L=polresultant(y^3+A*y+B,((x+b/3)-y)^2-(3*y^2+A),y);
R=L*2^24;
if(denominator(lift(R))!=1,error("noninteger cleared polynomial"));
print(vector(7,j,my(c=lift(polcoef(R,j-1,x)));[polcoef(c,0,z),polcoef(c,1,z)]));
