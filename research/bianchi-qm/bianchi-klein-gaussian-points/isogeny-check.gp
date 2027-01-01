{
K=bnfinit(w^2+1,1);ii=Mod(w,K.pol);
E0=ellinit([0,0,0,-2-ii,-1-ii],K);
read("bianchi-klein-gaussian-points/newcurve.gp");Enew=ellinit(vector(5,k,Mod(Anew[k],K.pol)),K);
Iso=ellisogeny(E0,[-1,0]);T=ellminimalmodel(ellinit(Iso[1],K));
if(Vec(T)[1..5]!=Vec(Enew)[1..5],error("not isogenous model"));
print("PASS exact degree2 isogeny from original to recovered point",Vec(T)[1..5]);
}
