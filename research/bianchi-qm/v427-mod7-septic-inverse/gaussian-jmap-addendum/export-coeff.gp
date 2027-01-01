{
read("bianchi-mod7-gaussian/compact-data.gp");
pairs=vector(2,k,C=if(k==1,co1,co2);vector(15,j,[polcoef(lift(C[j]),0,y),polcoef(lift(C[j]),1,y)]));
for(k=1,2,for(j=1,15,if(denominator(pairs[k][j])!=1,error("nonintegral coefficient"))));
write("bianchi-mod7-gaussian/coeff-pairs.txt",pairs);
print("PASS exact Gaussian coefficient export");
}
