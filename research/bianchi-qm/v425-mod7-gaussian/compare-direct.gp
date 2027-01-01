{
read("bianchi-mod7-gaussian/direct-compact-data.gp");
C1=vector(15,j,Mod(co1[j],y^2+1));C2=vector(15,j,Mod(co2[j],y^2+1));R1=vector(15,j,Mod(raw1[j],y^2+1));R2=vector(15,j,Mod(raw2[j],y^2+1));
read("bianchi-mod7-gaussian/compact-data.gp");
if(raw1!=R1 || raw2!=R2,error("raw direct mismatch"));
for(k=1,2,A=if(k==1,co1,co2);B=if(k==1,C1,C2);u=A[1]/B[1];if(u*B!=A,error("projective equivalence"));g=1/u;if(denominator(polcoef(lift(g),0,y))!=1 || denominator(polcoef(lift(g),1,y))!=1,error("Gaussian content"));print("orientation ",k," removed extra Gaussian content ",g," norm ",norm(g)));
print("PASS raw exact equality & primitive projective equivalence to independently reconstructed Gaussian quartics");
}
