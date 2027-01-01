x;y;z;t;w;
{
F0=-x^4+7*x^3*z+3*x^2*y^2-3*x^2*z^2-6*x*y*z^2+5*x*z^3+2*y^3*z-3*y^2*z^2+2*y*z^3-4*z^4;
read("bianchi-klein-q-generators/flex-data.gp");read("bianchi-klein-q-generators/cubic-data.gp");read("bianchi-klein-q-generators/triangle-data.gp");V=[x,y,z];Cub=sum(j=1,10,Mod(C[j],P)*prod(k=1,3,V[k]^mon[j][k]));
f=subst(F0,z,1);g=subst(Cub,z,1);rr=polresultant(f,g,y);rr/=pollead(rr,x);
print("affine intersection resultant degree ",poldegree(rr,x));
if(poldegree(rr,x)!=9,error("intersection affine degree"));
\\ The cubic factor for residual R exists over Q; extract squarefree
\\ odd-multiplicity factor of the polynomial (flex factors are double).
\\ Work over F24 in variable x, isolate the residual after removing gcd derivative squared.
d=gcd(rr,deriv(rr,x));d/=pollead(d,x);if(poldegree(d,x)!=3 || d!=prod(k=1,3,x-Mod(TT[k][1],P)),error("flex multiplicities"));
r=rr/d^2;if(type(r)!="t_POL"||rr!=d^2*r,error("poly division"));r= r/pollead(r,x);
r=liftall(r);if(poldegree(r,x)!=3 || poldegree(r,w)>0,error("not rational residual x cubic"));
print("rational residual x polynomial ",r," irreducible ",polisirreducible(r));
\\ For exact residual interpolation of y, reduce modulo r with x variable
\\ higher priority than y is awkward. Work over layer P(w), r(t), y.
\\ Build resultant in y after substituting x=t and modulo r(t), t>w.
Rt=subst(r,x,t);X=Mod(t,Rt);f2=subst(f,x,X);g2=subst(g,x,X);
G=gcd(f2,g2);print("residual gcd y degree ",poldegree(G,y));
if(poldegree(G,y)!=1,error("no residual y linear gcd"));
Y=-polcoef(G,0,y)/polcoef(G,1,y);YY=liftall(Y);if(poldegree(YY,w)>0,error("not rational residual y"));
print("rational residual y ",YY);if(poldegree(YY,t)!=2,error("residual collinear"));
if(substvec(F0,[x,y,z],[X,Y,1])!=0 || substvec(Cub,[x,y,z],[X,Y,1])!=0,error("bad R"));
write("bianchi-klein-q-generators/R-data.gp","RR=",r,";\nRY=",subst(YY,t,x),";");
print("PASS exact rational noncollinear residual degree-three divisor R");
}
