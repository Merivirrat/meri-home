x;y;z;t;w;
F0=-x^4+7*x^3*z+3*x^2*y^2-3*x^2*z^2-6*x*y*z^2+5*x*z^3+2*y^3*z-3*y^2*z^2+2*y*z^3-4*z^4;
VV=[x,y,z];G=vector(3,j,deriv(F0,VV[j]));
nextflex(Q)={my(dx=substvec(G[2],VV,Q),dy=-substvec(G[1],VV,Q),v,L,m);if(dx==0&&dy==0,error("zero tangent"));v=[Q[1]+t*dx,Q[2]+t*dy,1];L=substvec(F0,VV,v);if(sum(k=0,2,polcoef(L,k,t)!=0)>0 || polcoef(L,3,t)==0 || polcoef(L,4,t)==0,error("flex tangent"));m=-polcoef(L,3,t)/polcoef(L,4,t);[Q[1]+m*dx,Q[2]+m*dy,1]};
{
read("bianchi-klein-q-generators/flex-data.gp");
Q1=[Mod(w,P),Mod(Y0,P),1];Q2=nextflex(Q1);Q3=nextflex(Q2);if(nextflex(Q3)!=Q1 || #Set([Q1,Q2,Q3])!=3,error("flex triangle"));
TT=[Q1,Q2,Q3];if(#Set(vector(3,j,TT[j][1]))!=3,error("triangle x distinct"));write("bianchi-klein-q-generators/triangle-data.gp","TT=",liftall(TT),";");print("PASS exact cyclic flex triangle");
mon=concat(vector(4,i,vector(5-i,j,[i-1,j-1,5-i-j])));if(#mon!=10,error("monomials"));
M=vector(10,j,prod(k=1,3,VV[k]^mon[j][k]));
A=matrix(9,10,i,j,if(i<=6,
  my(Q=TT[(i+1)\2]);if(i%2,substvec(M[j],VV,Q),substvec(deriv(M[j],x)*G[2]-deriv(M[j],y)*G[1],VV,Q)),
  if(i==7,substvec(M[j],VV,[0,1,0]),if(i==8,substvec(deriv(M[j],x),VV,[0,1,0]),substvec(deriv(deriv(M[j],x),x)/2-3*deriv(M[j],z)/2,VV,[0,1,0])))
));
K=matker(A);if(matsize(K)!=[10,1],error("cubic dimension"));C=K[,1];s=0;for(j=1,10,if(C[j]!=0,s=C[j];break));C/=s;
Cub=sum(j=1,10,C[j]*M[j]);print("PASS unique triangle cubic");
for(j=1,3,Q=TT[j];dx=substvec(G[2],VV,Q);dy=-substvec(G[1],VV,Q);ft=substvec(Cub,VV,[Q[1]+t*dx,Q[2]+t*dy,1]);if(polcoef(ft,0,t)!=0||polcoef(ft,1,t)!=0||polcoef(ft,2,t)==0,error("flex cubic multiplicity")));
\\ z=-(3/2)x²+... at P0=(0:1:0), next term determined by F.
zz=-3*t^2/2;f0=substvec(F0,VV,[t,1,zz]);c3=-polcoef(f0,3,t)/2;zz+=c3*t^3;
if(sum(k=0,3,polcoef(substvec(F0,VV,[t,1,zz]),k,t)!=0)>0,error("P0 series"));
g0=substvec(Cub,VV,[t,1,zz]);if(sum(k=0,2,polcoef(g0,k,t)!=0)>0 || polcoef(g0,3,t)==0,error("P0 cubic multiplicity"));
print("PASS exactly 2 at each flex and 3 at rational P0");
write("bianchi-klein-q-generators/cubic-data.gp","mon=",mon,";\nC=",lift(C),";");
\\ Move rational D=P1-P0 to exact degree3 residual divisors of lines x=0, 2y+7z=0.
r0=substvec(F0,[x,z],[0,1]);r0/=pollead(r0,y);r1=substvec(F0,[y,z],[-7/2,1]);if(subst(r1,x,3/2)!=0 || subst(deriv(r1,x),x,3/2)==0,error("rational point/transversality"));r1/=x-3/2;r1/=pollead(r1,x);
if(poldegree(r0,y)!=3 || poldegree(r1,x)!=3,error("line residual cubics"));
if(poldegree(gcd(r0,deriv(r0,y)),y)>0 || poldegree(gcd(r1,deriv(r1,x)),x)>0,error("nonsep residual"));
print("line cubic residuals ",r0," ",r1);
n0=polresultant(r0,substvec(Cub,[x,z],[0,1]),y);n1=polresultant(r1,substvec(Cub,[y,z],[-7/2,1]),x);
if(n0==0 || n1==0,error("line intersects cubic support"));
AA=n0/n1;write("bianchi-klein-q-generators/fake-class.gp","a=",lift(AA),";");
print("PASS moved divisor evaluation exact");
}
