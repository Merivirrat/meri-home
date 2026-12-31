T=x^5+25*x^3-30*x^2-16;
L=[x+791508246,x^2+759839876*x+928750600,x^2+596135526*x+533278045];
v=vecmin(apply(a->valuation(a,2),Vec(T-prod(i=1,3,L[i]))));
rr=[valuation(polresultant(L[1],L[2]),2),valuation(polresultant(L[1],L[3]),2),valuation(polresultant(L[2],L[3]),2)];
if(v<30||sum(i=1,3,rr[i])!=2,error("Hensel bounds"));
print("factor product congruence v2 ",v," cross resultants ",rr);
cl=vector(2,i,my(d=poldisc(L[i+1]),v=valuation(d,2));if(v!=4,error("disc val"));lift(Mod(d/2^v,8)));
if(cl!=[7,3],error("quadratic classes"));print("quadratic factors squareclasses -1 and 3 ",cl);
if(lift(Mod(-29,8))!=3,error("K dyadic class"));print("projective splitting over K2 unramified degree two PASS");
