x;y;z;s;t;w;
{
read("bianchi-klein-gaussian-points/models.gp");F0=Fd;
read("bianchi-klein-gaussian-rank/flex-data.gp");read("bianchi-klein-gaussian-rank/cubic-data.gp");read("bianchi-klein-gaussian-rank/triangle-data.gp");
P=subst(P,w,ii);C=subst(C,w,ii);TT=subst(TT,w,ii);
V=[x,y,z];Cub=sum(j=1,10,Mod(C[j],P)*prod(k=1,3,V[k]^mon[j][k]));
f=subst(F0,z,1);g=subst(Cub,z,1);rr=polresultant(f,g,y);rr/=pollead(rr,x);
print("affine intersection resultant degree ",poldegree(rr,x));
if(poldegree(rr,x)!=9,error("intersection affine degree"));
d=gcd(rr,deriv(rr,x));d/=pollead(d,x);if(poldegree(d,x)!=3 || d!=prod(k=1,3,x-Mod(TT[k][1],P)),error("flex multiplicities"));
r=rr/d^2;if(type(r)!="t_POL"||rr!=d^2*r,error("poly division"));r=r/pollead(r,x);
r=liftall(r);if(poldegree(r,x)!=3 || poldegree(r,t)>0,error("not Gaussian residual x cubic"));r=subst(r,w,ii);
print("Gaussian residual x polynomial ",r);
Rt=subst(r,x,s);X=Mod(s,Rt);f2=subst(f,x,X);g2=subst(g,x,X);
GG=gcd(f2,g2);print("residual gcd y degree ",poldegree(GG,y));if(poldegree(GG,y)!=1,error("no residual y linear gcd"));
Y=-polcoef(GG,0,y)/polcoef(GG,1,y);YY=liftall(Y);if(poldegree(YY,t)>0,error("not Gaussian residual y"));
print("Gaussian residual y ", YY);if(poldegree(YY,s)!=2,error("residual collinear"));
if(substvec(F0,[x,y,z],[X,Y,1])!=0 || substvec(Cub,[x,y,z],[X,Y,1])!=0,error("bad R"));
write("bianchi-klein-gaussian-rank/R-data.gp","RR=",liftall(r),";\nRY=",subst(YY,s,x),";");
print("PASS exact Gaussian noncollinear residual degree-three divisor R");
}
