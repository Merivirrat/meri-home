{
read("bianchi-klein-gaussian-points/models.gp");
r=5*x^3+(2+ii)*x+4*(1+ii);d=x^2-x-1-ii;e=x^2+2*x+ii;s=x^3-3*x^2-(5*ii+4)*x-2*ii-3;
f0=substvec(Fd,[y,z],[x^2,1]);f1=substvec(Fd,[y,z],[1-x-x^2,1]);f2=substvec(Fd,[y,z],[x+1+ii,1]);f3=substvec(Fd,[y,z],[(1-x)/2,1]);
if(f0!=pollead(f0,x)/5*(x+1)*d*r||f1!=pollead(f1,x)*(x+1)*e*s||f2!=pollead(f2,x)*d*e||f3!=pollead(f3,x)*(x+1)^2*(x^2+5*x+3*ii+1),error("factorization"));
if(poldegree(f0,x)!=6||poldegree(f1,x)!=6,error("conic affine degree"));
\\ y=1 near P0, z=−3x²/2+O(x³) from F=0.
for(j=1,2,C=if(j==1,y*z-x^2,y*z-z^2+x*z+x^2);q=substvec(C,[y,z],[1,-3*x^2/2]);if(polcoef(q,0,x)!=0||polcoef(q,1,x)!=0||polcoef(q,2,x)==0,error("P0 order")));
print("PASS both conics have order two at P0 and exact complementary quadratic/cubic factors");
}
