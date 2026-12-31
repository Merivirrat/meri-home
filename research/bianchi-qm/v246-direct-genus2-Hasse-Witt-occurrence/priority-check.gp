read("control.gp");
disc0=-4*A^3-27*B^2;
BD=-64*A*B/disc0^3*x^6+64/3*A/disc0^2*x^5+16*A*B/disc0^2*x^4+224/27*A/disc0*x^3+4*A*B/disc0*x^2+4/3*A*x-A*B;
Bscaled=subst(BD,x,m*x/2);ratio=pollead(Bscaled)/pollead(C0);
if(Bscaled!=ratio*C0,Bscaled=subst(BD,x,-m*x/2);ratio=pollead(Bscaled)/pollead(C0));
if(Bscaled!=ratio*C0||!nfeltispower(K,ratio/d,2)||nfeltispower(K,ratio,2),error("BD published model twist comparison failed"));
print(["Bruin–Doerksen (8.3) exact comparison, d-twist",ratio]);
