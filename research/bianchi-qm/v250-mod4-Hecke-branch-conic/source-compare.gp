read("hecke-s4.gp");
targetD=sum(k=0,2,subst(lift(polcoef(Dz,k,y)),z,aT)*r^k);
read("source-mark.gp");
if(!nfeltispower(T,targetD/D,2,&s0),error("different target squareclass"));
print("PASS blind Hecke D equals actual target quadratic block-discriminant modulo T-squares");
print(["square root of ratio in T",nfbasistoalg(T,s0)]);
