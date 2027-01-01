{
read("bianchi-mod7-septic-inverse/gaussian-descended8.gp");
read("bianchi-mod7-gaussian/line-data.gp");
Ki=nfinit(y^2+1);P8K=subst(P8,y,Mod(y,y^2+1));
if(rnfpolredbest(Ki,P8K)!=P8new,error("relative reduction mismatch"));
print("PASS posthoc exact Gaussian relative octic equality");
}
