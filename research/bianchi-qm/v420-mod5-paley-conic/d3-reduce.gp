fldelt(v)=sum(i=1,6,subst(lift(v[i]),y,wF)*zF^pow[i]);
{
read("bianchi-mod5-paley-conic/d3-field-input.gp");read("bianchi-mod5-paley-conic/d3-conic-data.gp");
nf=nfinit(newP);wF=Mod(iz,newP);zF=Mod(z,newP);ww=Mod(y,y^2-y+1);
AB=matconcat([V1,V2]);AINV=AB^-1;
pow=[1,3,5,7,9,11];ZB=matrix(24,6,i,j,polcoef(lift(zF^pow[j]),i-1,z));WB=matrix(24,6,i,j,polcoef(lift(wF*zF^pow[j]),i-1,z));B=matconcat([ZB,WB]);
if(matrank(B)!=12,error("bad anti basis"));
AC=matrix(6,24);
for(j=1,24,
 a=lift(nf.zk[j]);anti=Mod((a-subst(a,z,-z))/2,newP);
 col=vector(24,i,polcoef(lift(anti),i-1,z))~;
 cc=matinverseimage(B,col);if(B*cc!=col,error("anti projection"));
 cv=vector(6,i,cc[i]+cc[i+6]*ww)~;AC[,j]=AINV*cv;
);
for(k=1,2,
 V=if(k==1,V1,V2);G=if(k==1,G1,G2);
 W=AC[3*k-2..3*k,];W=matconcat([W,ww*W]);
 ZW=matrix(6,matsize(W)[2],i,j,polcoef(lift(W[(i-1)%3+1,j]),if(i<=3,0,1),y));
 dd=denominator(ZW);if(denominator(dd*ZW)!=1,error("lattice denom"));
 lat=mathnf(dd*ZW)/dd;if(matsize(lat)!=[6,6],error("lattice rank"));
 zlat=matrix(3,6,i,j,lat[i,j]+ww*lat[i+3,j]);
 E=vector(6,j,nfeltembed(nf,fldelt(V*zlat[,j])));
 RR=matrix(24,6,i,j,if(i<=12,real(E[j][i]),imag(E[j][i-12])));
 U=qflll(RR);zred=zlat*U;
 chosen=matrix(3,0);
 for(j=1,6, T=matconcat([chosen,zred[,j]]);if(matrank(T)>matsize(chosen)[2],chosen=T);if(matsize(chosen)[2]==3,break));
 if(matsize(chosen)!=[3,3],error("rank"));
 newV=V*chosen;newG=chosen~*G*chosen;
 print("case ",k," new V ",newV," new G ",newG);
 write("bianchi-mod5-paley-conic/d3-reduced.gp","Vr",k,"=",newV,";");
 write("bianchi-mod5-paley-conic/d3-reduced.gp","Gr",k,"=",newG,";");
);
print("PASS reduced conics");
}
