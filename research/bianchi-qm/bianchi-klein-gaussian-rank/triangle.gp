x;y;z;s;t;w;
read("bianchi-klein-gaussian-points/models.gp");F0=Fd;
VV=[x,y,z];G=vector(3,j,deriv(F0,VV[j]));
nextflex(Q)={my(dx=substvec(G[2],VV,Q),dy=-substvec(G[1],VV,Q),v,L,m);if(dx==0&&dy==0,error("zero tangent"));v=[Q[1]+s*dx,Q[2]+s*dy,1];L=substvec(F0,VV,v);if(sum(k=0,2,polcoef(L,k,s)!=0)>0 || polcoef(L,3,s)==0 || polcoef(L,4,s)==0,error("flex tangent"));m=-polcoef(L,3,s)/polcoef(L,4,s);[Q[1]+m*dx,Q[2]+m*dy,1]};
{
read("bianchi-klein-gaussian-rank/flex-data.gp");P=subst(P,w,ii);Y0=subst(Y0,w,ii);
Q1=[Mod(t,P),Mod(Y0,P),1];Q2=nextflex(Q1);Q3=nextflex(Q2);if(nextflex(Q3)!=Q1 || #Set([Q1,Q2,Q3])!=3,error("flex triangle"));
TT=[Q1,Q2,Q3];if(#Set(vector(3,j,TT[j][1]))!=3,error("triangle x distinct"));write("bianchi-klein-gaussian-rank/triangle-data.gp","TT=",liftall(TT),";");print("PASS exact cyclic flex triangle");
mon=concat(vector(4,i,vector(5-i,j,[i-1,j-1,5-i-j])));if(#mon!=10,error("monomials"));M=vector(10,j,prod(k=1,3,VV[k]^mon[j][k]));
A=matrix(9,10,i,j,if(i<=6,
  my(Q=TT[(i+1)\2]);if(i%2,substvec(M[j],VV,Q),substvec(deriv(M[j],x)*G[2]-deriv(M[j],y)*G[1],VV,Q)),
  if(i==7,substvec(M[j],VV,[0,1,0]),if(i==8,substvec(deriv(M[j],x),VV,[0,1,0]),substvec(deriv(deriv(M[j],x),x)/2-3*deriv(M[j],z)/2,VV,[0,1,0])))
));
K=matker(A);if(matsize(K)!=[10,1],error("cubic dimension"));C=K[,1];c=0;for(j=1,10,if(C[j]!=0,c=C[j];break));C/=c;
Cub=sum(j=1,10,C[j]*M[j]);print("PASS unique triangle cubic");
for(j=1,3,Q=TT[j];dx=substvec(G[2],VV,Q);dy=-substvec(G[1],VV,Q);ft=substvec(Cub,VV,[Q[1]+s*dx,Q[2]+s*dy,1]);if(polcoef(ft,0,s)!=0||polcoef(ft,1,s)!=0||polcoef(ft,2,s)==0,error("flex cubic multiplicity")));
zz=-3*s^2/2;f0=substvec(F0,VV,[s,1,zz]);c3=-polcoef(f0,3,s)/2;zz+=c3*s^3;
if(sum(k=0,3,polcoef(substvec(F0,VV,[s,1,zz]),k,s)!=0)>0,error("P0 series"));
g0=substvec(Cub,VV,[s,1,zz]);if(sum(k=0,2,polcoef(g0,k,s)!=0)>0 || polcoef(g0,3,s)==0,error("P0 cubic multiplicity"));
print("PASS exactly 2 at each flex and 3 at rational P0");
write("bianchi-klein-gaussian-rank/cubic-data.gp","mon=",mon,";\nC=",liftall(C),";");
r0=substvec(F0,[x,z],[0,1]);r0/=pollead(r0,y);r1=substvec(F0,[y,z],[1,1]);if(subst(r1,x,-1)!=0 || subst(deriv(r1,x),x,-1)==0,error("rational point/transversality"));r1/=x+1;r1/=pollead(r1,x);
if(poldegree(r0,y)!=3 || poldegree(r1,x)!=3,error("line residual cubics"));
if(poldegree(gcd(r0,deriv(r0,y)),y)>0 || poldegree(gcd(r1,deriv(r1,x)),x)>0,error("nonsep residual"));
nn0=polresultant(r0,substvec(Cub,[x,z],[0,1]),y);nn1=polresultant(r1,substvec(Cub,[y,z],[1,1]),x);
if(nn0==0 || nn1==0,error("line intersects cubic support"));
AA=nn0/nn1;write("bianchi-klein-gaussian-rank/fake-class.gp","a=",liftall(AA),";");
print("PASS moved divisor evaluation exact");
}
