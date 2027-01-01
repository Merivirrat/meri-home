{
for(case=1,2,
 if(case==1,
  read("bianchi-mod7-axis-quartic/line-data.gp"); read("bianchi-mod7-septic/q-resolvent.gp");
  K=nfinit(y^2+7); q=Mod(y,y^2+7); aa=AA;bb=BB;p8=P8,
  read("bianchi-mod7-gaussian/line-data.gp"); read("bianchi-mod7-septic/gaussian-resolvent.gp");
  K=nfinit(y^4+16*y^2+36); ii=Mod(-(y^3+10*y)/12,K.pol);q=Mod((y^3+22*y)/12,K.pol);
  if(ii^2!=-1 || q^2!=-7,error("primitive biquadratic substitution"));
  aa=subst(AA,y,ii);bb=subst(BB,y,ii);p8=subst(P8,y,ii)
 );
 f7=(aa-q*bb/7)/2;g7=(aa+q*bb/7)/2;
 if(poldegree(f7)!=7 || poldegree(g7)!=7 || pollead(f7)!=1 || pollead(g7)!=1,error("septic degree"));
 if(matsize(nffactor(K,f7))[1]!=1 || matsize(nffactor(K,g7))[1]!=1,error("septic irreducibility"));
 if(matsize(nffactor(K,p8))[1]!=1,error("octic irreducibility"));
 print("case ",case," relative septic irreducibility PASS");
 d7=rnfdisc(K,f7)[1];e7=rnfdisc(K,g7)[1];d8=rnfdisc(K,p8)[1];
 if(idealhnf(K,d7)!=idealhnf(K,e7),error("septic discriminant character equality"));
 qd=idealdiv(K,d8,d7); if(denominator(qd)!=1,error("discriminant divisibility"));
 print("base disc ",K.disc," norm septic ",idealnorm(K,d7)," norm octic ",idealnorm(K,d8)," ratio ",idealnorm(K,qd));
 print("septic ideal factorization ",idealfactor(K,d7));
 print("octic ideal factorization ",idealfactor(K,d8));
 print("PASS relative discriminant divisibility");
 rd7=rnfpolredbest(K,f7,1);rg7=rnfpolredbest(K,g7,1);
 print("reduced septic A ",rd7[1]);print("reduced septic B ",rg7[1]);
 write("bianchi-mod7-septic/reduced-septics.gp","base",case,"=",K.pol,";");
 write("bianchi-mod7-septic/reduced-septics.gp","f",case,"=",rd7[1],";");
 write("bianchi-mod7-septic/reduced-septics.gp","g",case,"=",rg7[1],";");
);
print("PASS both relative septic fields and discriminant ideals");
}
