E=ellinit([0,164,0,6400,0]);print([ellminimalmodel(E)[1..5],ellrank(E),elltors(E)]);P=[-80,160];T=[-64,0];print([ellisoncurve(E,P),ellisoncurve(E,T),ellmul(E,P,2)]);for(i=0,3,for(j=0,1,print([i,j,elladd(E,ellmul(E,P,i),ellmul(E,T,j))])));
E=ellinit([0,-26,0,-343,0]);print([ellrank(E),elltors(E)]);P=[-7,28];for(i=0,5,print([i,ellmul(E,P,i)]));
