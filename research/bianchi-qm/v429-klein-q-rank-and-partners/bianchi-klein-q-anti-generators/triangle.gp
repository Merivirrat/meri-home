x;y;z;t;w;
F0=-x^4 + (-2*y - 12*z)*x^3 + (-30*y^2 - 6*z^2)*x^2 + (2*y^3 + 12*z*y^2 + 18*z^2*y)*x + (-16*y^4 - 34*z*y^3 + 6*z^2*y^2 + 8*z^3*y + 3*z^4);
VV=[x,y,z];G=vector(3,j,deriv(F0,VV[j]));
nextflex(Q)={my(dx=substvec(G[2],VV,Q),dy=-substvec(G[1],VV,Q),v,L,m);if(dx==0&&dy==0,error("zero tangent"));v=[Q[1]+t*dx,Q[2]+t*dy,1];L=substvec(F0,VV,v);if(sum(k=0,2,polcoef(L,k,t)!=0)>0 || polcoef(L,3,t)==0 || polcoef(L,4,t)==0,error("flex tangent"));m=-polcoef(L,3,t)/polcoef(L,4,t);[Q[1]+m*dx,Q[2]+m*dy,1]};
{
read("bianchi-klein-q-anti-generators/flex-data.gp");
Q1=[Mod(w,P),Mod(Y0,P),1];Q2=nextflex(Q1);Q3=nextflex(Q2);if(nextflex(Q3)!=Q1 || #Set([Q1,Q2,Q3])!=3,error("flex triangle"));
TT=[Q1,Q2,Q3];if(#Set(vector(3,j,TT[j][1]))!=3,error("triangle x distinct"));write("bianchi-klein-q-anti-generators/triangle-data.gp","TT=",liftall(TT),";");print("PASS exact cyclic flex triangle");
mon=concat(vector(4,i,vector(5-i,j,[i-1,j-1,5-i-j])));if(#mon!=10,error("monomials"));
M=vector(10,j,prod(k=1,3,VV[k]^mon[j][k]));
P0=[-1,-1,1];P1=[3/5,-21/20,1];if(substvec(F0,VV,P0)!=0||substvec(F0,VV,P1)!=0,error("points"));
y1=-substvec(G[1],VV,P0)/substvec(G[2],VV,P0);s0=substvec(F0,VV,[-1+t,-1+y1*t,1]);y2=-polcoef(s0,2,t)/substvec(G[2],VV,P0);
par=[-1+t,-1+y1*t+y2*t^2,1];
A=matrix(9,10,i,j,if(i<=6,
  my(Q=TT[(i+1)\2]);if(i%2,substvec(M[j],VV,Q),substvec(deriv(M[j],x)*G[2]-deriv(M[j],y)*G[1],VV,Q)),
  polcoef(substvec(M[j],VV,par),i-7,t)
));
K=matker(A);if(matsize(K)!=[10,1],error("cubic dimension"));C=K[,1];s=0;for(j=1,10,if(C[j]!=0,s=C[j];break));C/=s;
Cub=sum(j=1,10,C[j]*M[j]);print("PASS unique triangle cubic");
for(j=1,3,Q=TT[j];dx=substvec(G[2],VV,Q);dy=-substvec(G[1],VV,Q);ft=substvec(Cub,VV,[Q[1]+t*dx,Q[2]+t*dy,1]);if(polcoef(ft,0,t)!=0||polcoef(ft,1,t)!=0||polcoef(ft,2,t)==0,error("flex cubic multiplicity")));
\\ exact local cubic multiplicity at affine P0 through third order.
y3=-polcoef(substvec(F0,VV,par),3,t)/substvec(G[2],VV,P0);par[2]+=y3*t^3;
if(sum(k=0,3,polcoef(substvec(F0,VV,par),k,t)!=0)>0,error("P0 series"));
g0=substvec(Cub,VV,par);if(sum(k=0,2,polcoef(g0,k,t)!=0)>0 || polcoef(g0,3,t)==0,error("P0 cubic multiplicity"));
print("PASS exactly 2 at each flex and 3 at rational P0");
write("bianchi-klein-q-anti-generators/cubic-data.gp","mon=",mon,";\nC=",lift(C),";");
\\ Move D=P1-P0 by div((x+z)/(20y+21z)).
r0=substvec(F0,[x,z],[-1,1]);if(subst(r0,y,-1)!=0||subst(deriv(r0,y),y,-1)==0,error("P0 line transversality"));r0/=y+1;r0/=pollead(r0,y);
r1=substvec(F0,[y,z],[-21/20,1]);if(subst(r1,x,3/5)!=0 || subst(deriv(r1,x),x,3/5)==0,error("P1 line transversality"));r1/=x-3/5;r1/=pollead(r1,x);
if(poldegree(r0,y)!=3 || poldegree(r1,x)!=3,error("line residual cubics"));
if(poldegree(gcd(r0,deriv(r0,y)),y)>0 || poldegree(gcd(r1,deriv(r1,x)),x)>0,error("nonsep residual"));
print("line cubic residuals ",r0," ",r1);
n0=polresultant(r0,substvec(Cub,[x,z],[-1,1]),y);n1=polresultant(r1,substvec(Cub,[y,z],[-21/20,1]),x);
if(n0==0 || n1==0,error("line intersects cubic support"));
AA=n0/n1;write("bianchi-klein-q-anti-generators/fake-class.gp","a=",lift(AA),";");
print("PASS moved divisor evaluation exact");
}
