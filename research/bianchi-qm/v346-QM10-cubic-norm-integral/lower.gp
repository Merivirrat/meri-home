C(T)=-243*T^6+286*T^3-27;
Z=[9*x^2-3*x+1,19*x^2+6*x+7];Y=[64*x/3-32/9,(1915*x-1607)/361];
for(i=1,2,if(Mod(Y[i]^2-C(x),Z[i]),error("missing divisor")));
c=124/27;F=bnfinit(y^3-3);h=Mod(y,F.pol);E0=ellinit([0,-27,0,-18*c,-3*c^2]);E=ellminimalmodel(E0,&tr);
if(E[1..5]!=[1,-1,1,-1649,-25391]||tr!=[2/3,80/9,1/3,4/27],error("short/minimal model"));
if(4*(4*(x/4)^3-3*(x/4)^2-6594*x/4-101563)*4!=x^3-3*x^2-26376*x-1625008,error("complete square"));
if(#nfroots(F,x^3-3*x^2-26376*x-1625008),error("rational 2-torsion"));
s=Mod(9,11);if(s^3!=3,error("cubic reduction"));rows=matrix(2,2);
{for(j=1,2,my(e=[3,4][j]);if((e^3-27*e^2-18*c*e-3*c^2)%11,error("not torsion root"));for(i=1,2,my(T=Mod(x,subst(Z[i],x,x*Mod(1,11))),v=norm(c*s*T-e*(s*T-1)^2));if(!v||!norm(s*T-1),error("bad numerator or denominator"));rows[j,i]=!issquare(v)));}
if(rows!=[1,0;1,1],error("bad independence witness",rows));print(["lower witnesses",rows]);print("PASS rank at least two.");
