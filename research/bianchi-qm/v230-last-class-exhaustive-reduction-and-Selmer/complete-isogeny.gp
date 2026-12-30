default(parisizemax,4000000000);
K=bnfinit(y^2-y+8,1);a=Mod(y,K.pol);
E=ellinit([81648*a-2083104,-70462224*a+1134930960],K);
Z=ellisomat(E,0,1);
print(Z);
print("classes ",#Z[1]," matrix ",Z[2]);
