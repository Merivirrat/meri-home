E=ellinit([0,37,0,160,0]);P=[-8,24];Q=[0,0];if(!ellisoncurve(E,P)||!ellisoncurve(E,Q),error("point"));
S=Set();for(i=0,5,for(j=0,1,my(R=elladd(E,ellmul(E,P,i),ellmul(E,Q,j)));S=setunion(S,[R])));print(S);
if(#S!=12||ellmul(E,P,6)!=[0]||ellmul(E,Q,2)!=[0],error("order"));print("PASS twelve torsion points");
