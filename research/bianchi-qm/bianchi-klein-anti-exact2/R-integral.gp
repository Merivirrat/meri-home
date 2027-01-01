{
read("bianchi-klein-q-anti-generators/R-data.gp");D=288561066221;P=D^3*subst(RR,x,x/D);if(denominator(content(P))!=1||pollead(P)!=1,error("integral scaled root"));
R=polredbest(P,1);N=nfinit(R[1]);xx=R[2]/D;yy=subst(RY,x,xx);
if(subst(RR,x,xx)!=0,error("root"));
read("bianchi-klein-q-chabauty/anti-transform-data.gp");if(substvec(Fa,[x,y,z],[xx,yy,1])!=0,error("R point"));
print("R absolute field ",N.pol," disc ",N.disc," integral basis ",N.zk);
if(Mod(subst(RR,x,3/5),11)==0,error("P1 overlaps R at11"));
for(pn=1,2,p=[5,11][pn];a=nfalgtobasis(N,xx);b=nfalgtobasis(N,yy);print("p=",p," denominators ",denominator(a)," ",denominator(b));
 if(denominator(a)%p==0||denominator(b)%p==0,error("not integral locally"));
 M=matrix(3,6,i,j,0);V=[1,xx,yy,xx^2,xx*yy,yy^2];for(j=1,6,M[,j]=nfalgtobasis(N,V[j]));
 print("order rank ",matrank(Mod(M,p)));if(matrank(Mod(M,p))!=3,error("not saturated order"));
);
mon=concat(vector(5,i,vector(6-i,j,[i-1,j-1,6-i-j])));A=matrix(3,15,i,j,0);for(j=1,15,A[,j]=nfalgtobasis(N,xx^mon[j][1]*yy^mon[j][2]));
write("bianchi-klein-anti-exact2/R-eval.txt",vector(3,i,vector(15,j,[numerator(A[i,j]),denominator(A[i,j])])));
print("PASS actual integral R order, padding disjoint at5/11 and exact evaluation matrix all quartic monomials");
}
