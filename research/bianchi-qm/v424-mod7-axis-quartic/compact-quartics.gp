{
read("bianchi-mod7-axis-quartic/axis-control-data.gp");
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
 gg=gcd(co);co/=gg;
 print("case ",e," exact CRT from trace field PASS, primitive coeff ",co);
 write("bianchi-mod7-axis-quartic/compact-data.gp","co",k,"=",co,";");
);
write("bianchi-mod7-axis-quartic/compact-data.gp","mon=",mons,";");
print("PASS compact quartics exact from eigenspaces and independent CRT");
}
