\\ Independent addition/doubling on the integral Jacobian charts with generalized Weierstrass a2=A.
jacdbl(Q)={my(X=Q[1],Y=Q[2],Z=Q[3],s=2*Y,d=3*X^2+2*A*X*Z^2+B*Z^4,zz=s*Z,xx=d^2-A*zz^2-2*X*s^2);[xx,d*(X*s^2-xx)-Y*s^3,zz]};
jacadd(Q)={my(X=Q[1],Y=Q[2],Z=Q[3],d=x0*Z^2-X,m=y0*Z^3-Y);if(reduce5(d)==0&&reduce5(m)==0,my(ix=invr(Z),x=X*ix^2,y=Y*ix^3,sl=(x0^2+x*x0+x^2+A*(x0+x)+B)*invr(y0+y),xx=sl^2-A-x-x0);return([xx,sl*(x-xx)-y,1+0*R]));my(zz=d*Z,xx=m^2-A*zz^2-(X+x0*Z^2)*d^2);[xx,m*(X*d^2-xx)-Y*d^3,zz]};
{for(i=1,3,for(j=1,3,h=hh[i];k=kk[j];q=h^2-k*h+1;a=-27*q;A=2*a*(7-k^2);B=a^2*(k^2-1)^2;u=h+invr(h);x0=a*(k+1)^2*(u+2)*invr(u-2);w=4*(h-invr(h))*invr(h);y0=4*a*(k+1)^2*w*invr((u-2)^2);qq=[x0,y0,1+0*R];bs=binary(M);for(sj=2,#bs,qq=jacdbl(qq);if(bs[sj],qq=jacadd(qq));if(reduce5(qq[1])==0&&reduce5(qq[2])==0&&reduce5(qq[3])==0,error("degenerate rep")));if(reduce5(qq[2])==0||reduce5(qq[3])!=0,error("formal pole"));if(quo5(-qq[1]*qq[3]*invr(qq[2]))!=L[3*i-3+j],error("arith mismatch"))))}
if(matrank(J)!=3||matrank(matconcat([J;Mat(L)]))!=4,error("jet independent sanity"));
print("Nine Jacobian chart scalar multiples exactly agree with division polynomials at precision 25. PASS.");
