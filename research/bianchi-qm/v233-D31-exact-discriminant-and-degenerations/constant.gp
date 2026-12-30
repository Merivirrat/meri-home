r=eval(readstr("resultant-interp.txt")[1]);
P9=10077696000000*u^9-80705548800000*u^8+156399543360000*u^7-96960150738000*u^6-32349474144000*u^5+69265755212400*u^4-28534081960800*u^3-13464936180*u^2+2659075544880*u-489014528231;
R=(10*u^3-1)*P9^14;
if(r%R!=0,error("not divisible"));C=r/R;
if(poldegree(C,u)!=0,error("not constant"));print("constant=",C);print("factor=",factor(polcoeff(C,0,u)));print("P9 irreducible=",polisirreducible(P9));print("cubic irreducible=",polisirreducible(10*u^3-1));quit
