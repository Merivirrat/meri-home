gcdG(a,b)={
 while(b!=0,my(q=a/b,qq,r);qq=Mod(round(polcoef(lift(q),0,y))+round(polcoef(lift(q),1,y))*y,y^2+1);r=a-b*qq;a=b;b=r);
 a
};
{
read("bianchi-mod7-gaussian/axis-control-data.gp");
K=nfinit(y^2+1);ii=Mod(y,y^2+1);
sy=polsym(P42,82);G=matrix(21,21,i,j,sy[2*i+2*j-1]/2);
P=G^-1*AA/56;S=G^-1*BB/392;
if(P^2!=P || matrank(P)!=6 || S^2!=P || P*S!=S || S*P!=S || P~*G!=G*P || S~*G!=-G*S,error("projectors"));
zz=Mod(x,P42);pow=vector(21,i,zz^(2*i-1));
for(k=1,2,e=2*k-3;V=G^-1*if(k==1,MomM,MomP);
 if(matrank(V)!=3 || S*V!=e*V || P*V!=V,error("compact eigenbasis failure"));
 f=vector(3,j,sum(i=1,21,V[i,j]*pow[i]));
 co=vector(15,j,my(a=mons[j][1],b=mons[j][2],c=mons[j][3]);(4!/(a!*b!*c!))*trace(f[1]^a*f[2]^b*f[3]^c)/2);
 if(co!=Vec(CP[k,]),error("compact quartic CRT mismatch"));
 if(co==vector(15,j,0),error("zero quartic"));
 gg=0;for(j=1,15,if(denominator(polcoef(lift(co[j]),0,y))!=1 || denominator(polcoef(lift(co[j]),1,y))!=1,error("nonintegral raw coeff"));gg=gcdG(gg,co[j]));
 raw=co;co/=gg;
 for(j=1,15,if(denominator(polcoef(lift(co[j]),0,y))!=1 || denominator(polcoef(lift(co[j]),1,y))!=1,error("nonintegral primitive")));
 write("bianchi-mod7-gaussian/compact-data.gp","co",k,"=",co,";");
 write("bianchi-mod7-gaussian/compact-data.gp","raw",k,"=",raw,";");
 print("case ",e," exact CRT from trace field; primitive coeff ",co);
);
write("bianchi-mod7-gaussian/compact-data.gp","mon=",mons,";");
print("PASS both compact quartics exact from Q(i) eigenspaces and CRT");
}
