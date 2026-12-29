E=ellminimalmodel(ellinit([-27*505,27*22682]));
print("E0=",E[1..5]," conductor=",ellglobalred(E)[1]," rank=",ellrank(E)," torsion=",elltors(E));
if(E[1..5]!=[1,0,1,-11,12]||ellrank(E)[2]!=0||elltors(E)[1]!=6,error("E0"));
T=ellmul(E,[0,3],3);if(T!=[7/4,-11/8],error("2 torsion"));
for(i=1,2,D=[-53,-1187][i];T=ellminimalmodel(elltwist(E,quaddisc(D)));print("Delta=",D," rank=",ellrank(T)," torsion=",elltors(T)));
for(i=1,2,t0=[-4,-9][i];h=[2,3][i];P=x^4+2*x^3+2*x^2+t0;print("t0=",t0," quartic group=",polgalois(P)," disc=",poldisc(P));f=y^3+y^2-(4*t0+1)*y-1;print("cubic disc=",poldisc(f)," field disc=",nfinit(f).disc);d=Mod(y,f);s0=2*h/(d+1);if(s0^3-2*h*s0^2+2*s0-2*h!=0,error("seed"));print("seed minpoly=",minpoly(s0,x)));
