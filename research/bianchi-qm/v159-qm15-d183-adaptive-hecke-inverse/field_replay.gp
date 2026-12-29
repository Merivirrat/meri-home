/* Geometry verification only, after the inverse. */
read("extract.gp");
assert(a)=if(!a,error("assertion failed"));
s0=9; y0=12*wM; X=2*sM*(y0+sM*s0*s0);Y=(X^2-324)/(2*sM*s0);
assert(y0^2==-(3*s0*s0+1)*(s0*s0+27));
assert(Y^2==(X-82)*(X-18)*(X+18));
Tr=(X-50)/16;
z=varhigher("z");
rr=nfroots(bm,z^2-Tr*z+1);
assert(#rr==2);
P0=x^4+67*x^3-111*x^2+67*x+1;
W0=anti*K3*sol2[3];
{for(i=1,2,
 tt=rr[i];v=Y/(64*(1-1/tt^2));
 qq=(tt^2+21/2*tt+1+5*v)/(tt-1)^2;
 assert(v^2==tt*(tt^2+17/4*tt+1));
 assert((tt-1)^2*(qq-1)^2==25*tt*qq);
 assert(minpoly(tt)==P0&&minpoly(qq)==P0);
 CC=Mod(Mat([coords(tt),coords(qq)]),3);
 assert(matrank(CC)==2&&matrank(concat(CC,W0))==2);
 print("exact t/tprime unit coordinates ",coords(tt)," ",coords(qq));
 print("exact cubic span matches candidate plane 3")
)};
print("quartic group ",polgalois(P0)," L polynomial ",subst(P0,x,x^3));
