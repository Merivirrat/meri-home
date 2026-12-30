K=bnfinit(y^2-y+15,1);a=Mod(y,K.pol);J=[idealhnf(K,-30+4*a),idealhnf(K,30+12*a,-60+14*a),idealhnf(K,60,20*a)];print(J);
for(k=1,3,S=Set(concat(idealfactor(K,J[k])[,1]~,idealprimedec(K,2)));G=concat(apply(z->Mod(z,K.pol),bnfsunit(K,S)[1]),[-1]);print("case ",k," S ",S);print("G ",G);print("vals ",matrix(#S,#G,i,j,idealval(K,G[j],S[i]))));
